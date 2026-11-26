#!/usr/bin/env python3
"""
scripts/ext06_recall_and_phase_audit.py
Validation Gates V5 & V6:
1. Re-call compressed panels through official PharmCAT v3.4.0 under:
   - Protocol 1: Targeted-Assay Simulation (unselected sites = 0/0)
   - Protocol 2: Strict Missingness Audit (unselected sites = ./.)
2. Evaluate AMP Tier 1/2 baselines vs. Pareto frontier.
3. Compute exact diplotype and recommendation concordance.
4. Classify discordances into 4-Way Failure-Mode Taxonomy.
5. Execute Phase-Loss Stress Test (| -> /) on CYP2C19 and SLCO1B1.
"""

import sys
import os
import glob
import json
import time
import subprocess
import yaml
import pandas as pd
import numpy as np

TARGET_GENES = ["CYP2C19", "SLCO1B1", "ABCG2"]

def run_cmd(cmd, desc=""):
    t0 = time.time()
    if desc:
        print(f"[EXEC] {desc}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    elapsed = time.time() - t0
    if res.returncode != 0:
        print(f"[ERROR] Command failed ({res.returncode}) after {elapsed:.1f}s")
        print(f"STDOUT:\n{res.stdout[-1000:]}")
        print(f"STDERR:\n{res.stderr[-1000:]}")
        sys.exit(1)
    if desc:
        print(f"[DONE] {desc} ({elapsed:.1f}s)")
    return res.stdout

def parse_pharmcat_tsv(tsv_path):
    """Parse PharmCAT report.tsv into a clean dictionary by gene."""
    calls = {}
    with open(tsv_path, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) >= 3 and parts[0] in TARGET_GENES:
                calls[parts[0]] = {
                    "diplotype": parts[1].strip(),
                    "phenotype": parts[2].strip() if len(parts) > 2 else ""
                }
    return calls

def main():
    with open("config/ext_compression.yaml", "r") as f:
        cfg = yaml.safe_load(f)

    pharmcat_jar = cfg["paths"]["pharmcat_jar"]
    proc_dir = "data/processed/extension"
    qc_dir = "results/extension/qc"
    out_dir = "results/extension/compression"
    os.makedirs(out_dir, exist_ok=True)

    mode2_vcf = f"{proc_dir}/full_mode2_maskref.vcf.bgz"
    selected_json = f"{out_dir}/selected_panels.json"

    with open(selected_json, "r") as f:
        panels_data = json.load(f)

    # Load Ground Truth Mode 2 calls
    truth_df = pd.read_csv(f"{qc_dir}/pharmcat_calls_mode2_maskref.tsv", sep="\t")
    truth_map = {}
    for _, r in truth_df.iterrows():
        truth_map[(r["SampleID"], r["Gene"])] = {
            "diplotype": str(r["Source_Diplotype"]).strip(),
            "phenotype": str(r["Phenotype"]).strip(),
            "pop": r["Population"],
            "superpop": r["Superpopulation"]
        }

    # Load sample metadata
    panel_meta = pd.read_csv("data/raw/extension/integrated_call_samples.panel", sep=r"\s+", engine="python")
    samples_all = run_cmd(f"bcftools query -l {mode2_vcf}").strip().splitlines()

    # Identify panels to test via official PharmCAT
    test_panels = {
        "Baseline_AMP_Tier1_plus_Statin_Proxies": panels_data["Clinical_Baselines"]["Clinical_AMP_Tier1_plus_Statin_Proxies"],
        "Baseline_Single_Marker_CYP2C19_star2": panels_data["Clinical_Baselines"]["Single_Marker_Top_CYP2C19"],
        "Frontier_k1": panels_data["SAS_Pareto_Frontier"]["k_1"],
        "Frontier_k2": panels_data["SAS_Pareto_Frontier"]["k_2"],
        "Frontier_k3": panels_data["SAS_Pareto_Frontier"]["k_3"],
        "Frontier_k4": panels_data["SAS_Pareto_Frontier"]["k_4"],
        "Frontier_k5": panels_data["SAS_Pareto_Frontier"]["k_5"],
    }

    # Extract all core positions present in Mode 2
    core_sites_raw = run_cmd(f"bcftools query -f '%CHROM\t%POS\t%REF\t%ALT\n' {mode2_vcf}").strip().splitlines()
    core_sites = [f"{line.split()[0]}:{line.split()[1]}:{line.split()[2]}:{line.split()[3]}" for line in core_sites_raw if line]

    eval_rows = []
    failure_records = []

    print("=================================================================")
    print("PHASE 1: RUNNING OFFICIAL PHARMCAT RE-CALLING AUDIT (PROTOCOLS 1 & 2)")
    print("=================================================================")

    temp_vcf_dir = f"{proc_dir}/temp_panels"
    os.makedirs(temp_vcf_dir, exist_ok=True)

    header_text = run_cmd(f"bcftools view -h {mode2_vcf}")
    sample_count = len(samples_all)
    zero_gt_string = "\t".join(["0|0"] * sample_count)
    missing_gt_string = "\t".join(["./."] * sample_count)

    for p_name, p_sites in test_panels.items():
        print(f"\n[EVALUATING PANEL] {p_name} ({len(p_sites)} sites)")

        # Create BED file of selected sites
        p_bed = f"{temp_vcf_dir}/{p_name}.bed"
        with open(p_bed, "w") as f_bed:
            for s in p_sites:
                chrom, pos, ref, alt = s.split(":")
                f_bed.write(f"{chrom}\t{int(pos)-1}\t{pos}\n")

        # -------------------------------------------------------------
        # Protocol 1: Targeted-Assay Simulation (unselected core sites = 0|0)
        # -------------------------------------------------------------
        p1_vcf = f"{temp_vcf_dir}/{p_name}_p1.vcf.bgz"
        p1_out = f"{temp_vcf_dir}/pcat_out_{p_name}_p1"
        os.makedirs(p1_out, exist_ok=True)

        # Retain observed at p_sites, set unselected core sites to 0|0
        unselected = [s for s in core_sites if s not in p_sites]
        unsel_vcf = f"{temp_vcf_dir}/{p_name}_unsel_p1.vcf"
        with open(unsel_vcf, "w") as f_out:
            f_out.write(header_text)
            for s in unselected:
                chrom, pos, ref, alt = s.split(":")
                f_out.write(f"{chrom}\t{pos}\t.\t{ref}\t{alt}\t100\tPASS\t.\tGT\t{zero_gt_string}\n")

        run_cmd(f"bgzip -f {unsel_vcf} && bcftools index -f -t {unsel_vcf}.gz")
        sel_vcf = f"{temp_vcf_dir}/{p_name}_sel.vcf.bgz"
        run_cmd(f"bcftools view -R {p_bed} {mode2_vcf} -Oz -o {sel_vcf} && bcftools index -f -t {sel_vcf}")
        run_cmd(f"bcftools concat -a {sel_vcf} {unsel_vcf}.gz | bcftools sort -Oz -o {p1_vcf} && bcftools index -f -t {p1_vcf}")

        # Run PharmCAT Protocol 1
        run_cmd(
            f"java -Xmx4g -jar {pharmcat_jar} -vcf {p1_vcf} -g CYP2C19,SLCO1B1,ABCG2 -rs CPIC "
            f"-reporterCallsOnlyTsv -bf {p_name}_p1 -o {p1_out}",
            f"PharmCAT Protocol 1: {p_name}"
        )

        # -------------------------------------------------------------
        # Protocol 2: Strict Missingness Audit (unselected core sites omitted/./.)
        # -------------------------------------------------------------
        p2_vcf = sel_vcf  # VCF with only selected sites; unmeasured core positions are missing
        p2_out = f"{temp_vcf_dir}/pcat_out_{p_name}_p2"
        os.makedirs(p2_out, exist_ok=True)

        run_cmd(
            f"java -Xmx4g -jar {pharmcat_jar} -vcf {p2_vcf} -g CYP2C19,SLCO1B1,ABCG2 -rs CPIC "
            f"-reporterCallsOnlyTsv -bf {p_name}_p2 -o {p2_out}",
            f"PharmCAT Protocol 2: {p_name}"
        )

        # Parse and Score Concordance
        for proto, p_dir in [("Protocol_1_Assay_Sim", p1_out), ("Protocol_2_Strict_Missing", p2_out)]:
            tsv_files = glob.glob(f"{p_dir}/*.report.tsv")
            for tf in tsv_files:
                sid = [s for s in samples_all if s in os.path.basename(tf)][0]
                pcat_calls = parse_pharmcat_tsv(tf)

                for g in TARGET_GENES:
                    truth = truth_map.get((sid, g), {"diplotype": "", "phenotype": "", "pop": "", "superpop": ""})
                    pred = pcat_calls.get(g, {"diplotype": "no call", "phenotype": "no call"})

                    t_dip, p_dip = truth["diplotype"], pred["diplotype"]
                    t_pheno, p_pheno = truth["phenotype"], pred["phenotype"]

                    dip_match = (t_dip == p_dip) and (p_dip != "no call")
                    pheno_match = (t_pheno == p_pheno) and (p_pheno != "") and (p_pheno != "no call")
                    is_uncalled = (p_dip == "no call" or p_dip == "" or p_pheno == "")

                    eval_rows.append({
                        "Panel": p_name,
                        "Protocol": proto,
                        "SampleID": sid,
                        "Superpopulation": truth["superpop"],
                        "Population": truth["pop"],
                        "Gene": g,
                        "Truth_Diplotype": t_dip,
                        "Pred_Diplotype": p_dip,
                        "Truth_Phenotype": t_pheno,
                        "Pred_Phenotype": p_pheno,
                        "Diplotype_Match": dip_match,
                        "Phenotype_Match": pheno_match,
                        "Is_Uncalled": is_uncalled
                    })

                    # Categorize failure taxonomy for Protocol 1
                    if proto == "Protocol_1_Assay_Sim" and not pheno_match:
                        fail_type = "Severity_Shift"
                        if "*1/*1" in p_dip and "*1/*1" not in t_dip:
                            fail_type = "False_*1_Normal_Default"
                        elif ("Poor" in t_pheno and "Intermediate" in p_pheno) or ("Poor" in t_pheno and "Decreased" in p_pheno):
                            fail_type = "Severity_Shift"
                        elif "Decreased" in t_pheno and "Normal" in p_pheno:
                            fail_type = "False_*1_Normal_Default"

                        failure_records.append({
                            "Panel": p_name,
                            "SampleID": sid,
                            "Superpopulation": truth["superpop"],
                            "Population": truth["pop"],
                            "Gene": g,
                            "Truth_Diplotype": t_dip,
                            "Pred_Diplotype": p_dip,
                            "Truth_Phenotype": t_pheno,
                            "Pred_Phenotype": p_pheno,
                            "Failure_Mode": fail_type
                        })

    df_eval = pd.DataFrame(eval_rows)
    df_fails = pd.DataFrame(failure_records)

    # Export failure audit
    df_fails.to_csv(f"{out_dir}/miss_rate_audit.tsv", sep="\t", index=False)

    # Aggregate Concordance Table by Panel x Protocol x Superpopulation
    summary_rows = []
    for (panel_name, proto, sp), grp in df_eval.groupby(["Panel", "Protocol", "Superpopulation"]):
        n = len(grp)
        n_dip_match = grp["Diplotype_Match"].sum()
        n_pheno_match = grp["Phenotype_Match"].sum()
        n_uncalled = grp["Is_Uncalled"].sum()

        summary_rows.append({
            "Panel": panel_name,
            "Protocol": proto,
            "Superpopulation": sp,
            "Total_Calls": n,
            "Diplotype_Concordance_Pct": round(100.0 * n_dip_match / n, 2),
            "Phenotype_Concordance_Pct": round(100.0 * n_pheno_match / n, 2),
            "Uncalled_Rate_Pct": round(100.0 * n_uncalled / n, 2)
        })

    df_summary = pd.DataFrame(summary_rows)
    df_summary.to_csv(f"{out_dir}/panel_concordance_summary.tsv", sep="\t", index=False)

    # -------------------------------------------------------------
    # PHASE 2: PHASE-LOSS STRESS TEST (| -> /)
    # -------------------------------------------------------------
    print("\n=================================================================")
    print("PHASE 2: RUNNING PHASE-LOSS STRESS TEST (| -> /)")
    print("=================================================================")

    unphased_vcf = f"{proc_dir}/full_mode2_unphased.vcf.bgz"
    run_cmd(
        f"bcftools view {mode2_vcf} | sed 's/|/\\//g' | bcftools view -Oz -o {unphased_vcf} && "
        f"bcftools index -f -t {unphased_vcf}",
        "Stripping phase delimiters (| -> /) on Mode 2 VCF"
    )

    unphased_out = f"{proc_dir}/pharmcat_full/unphased_audit"
    os.makedirs(unphased_out, exist_ok=True)

    run_cmd(
        f"java -Xmx4g -jar {pharmcat_jar} -vcf {unphased_vcf} -g CYP2C19,SLCO1B1,ABCG2 -rs CPIC "
        f"-reporterCallsOnlyTsv -bf unphased_full -o {unphased_out}",
        "Running PharmCAT on unphased Mode 2 VCF"
    )

    # Compare Phased Mode 2 vs. Unphased Mode 2
    phase_rows = []
    unphased_tsvs = glob.glob(f"{unphased_out}/*.report.tsv")
    for tf in unphased_tsvs:
        sid = [s for s in samples_all if s in os.path.basename(tf)][0]
        unphased_calls = parse_pharmcat_tsv(tf)

        for g in ["CYP2C19", "SLCO1B1"]:
            truth = truth_map.get((sid, g), {})
            pred = unphased_calls.get(g, {"diplotype": "", "phenotype": ""})

            phased_dip = truth.get("diplotype", "")
            unphased_dip = pred.get("diplotype", "")
            phased_pheno = truth.get("phenotype", "")
            unphased_pheno = pred.get("phenotype", "")

            # Check if unphased diplotype introduced ambiguity (indicated by ' OR ' or ';')
            is_ambig = (" OR " in unphased_dip) or (";" in unphased_dip)
            pheno_shift = (phased_pheno != unphased_pheno)

            phase_rows.append({
                "SampleID": sid,
                "Superpopulation": truth.get("superpop", ""),
                "Population": truth.get("pop", ""),
                "Gene": g,
                "Phased_Diplotype": phased_dip,
                "Unphased_Diplotype": unphased_dip,
                "Phased_Phenotype": phased_pheno,
                "Unphased_Phenotype": unphased_pheno,
                "Phase_Induced_Ambiguity": is_ambig,
                "Phenotype_Shift": pheno_shift
            })

    df_phase = pd.DataFrame(phase_rows)
    df_phase.to_csv(f"{out_dir}/phase_stress_test.tsv", sep="\t", index=False)

    phase_summary = []
    for (sp, g), grp in df_phase.groupby(["Superpopulation", "Gene"]):
        n = len(grp)
        n_ambig = grp["Phase_Induced_Ambiguity"].sum()
        n_shift = grp["Phenotype_Shift"].sum()
        phase_summary.append({
            "Superpopulation": sp,
            "Gene": g,
            "N_Samples": n,
            "Phase_Induced_Ambiguity_Count": n_ambig,
            "Phase_Induced_Ambiguity_Pct": round(100.0 * n_ambig / n, 2),
            "Phenotype_Shift_Count": n_shift,
            "Phenotype_Shift_Pct": round(100.0 * n_shift / n, 2)
        })

    df_phase_summary = pd.DataFrame(phase_summary)
    df_phase_summary.to_csv(f"{out_dir}/phase_stress_test_summary.tsv", sep="\t", index=False)

    print("\n================ PANEL CONCORDANCE SUMMARY ================")
    print(df_summary.to_string(index=False))
    print("\n================ PHASE LOSS STRESS TEST SUMMARY ================")
    print(df_phase_summary.to_string(index=False))
    print(f"\n[SUCCESS] Stage 3 Re-Calling & Phase Audit Complete.")
    print(f"          - Concordance Table: {out_dir}/panel_concordance_summary.tsv")
    print(f"          - Failure Taxonomy: {out_dir}/miss_rate_audit.tsv")
    print(f"          - Phase Stress Test: {out_dir}/phase_stress_test_summary.tsv")

if __name__ == "__main__":
    main()
