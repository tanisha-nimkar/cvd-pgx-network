#!/usr/bin/env python3
"""
scripts/ext06_recall_and_phase_audit.py (Audited ext-v2.0)
1. Official PharmCAT v3.4.0 re-calling of candidate panels under:
   - Protocol 1: Targeted-Assay Simulation (with GRCh38 functional *1 consensus fix)
   - Protocol 2: Strict Missingness Audit (panel-only VCF)
2. Three-tier concordance audit: Diplotype, Phenotype, and CPIC Actionability.
3. Corrected 4-way failure taxonomy.
4. Corrected phase-loss stress test with normalized string handling.
"""

import os
import glob
import json
import subprocess
import yaml
import pandas as pd
import numpy as np

TARGET_GENES = ["CYP2C19", "SLCO1B1", "ABCG2"]

def run_cmd(cmd, desc=""):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Failed ({desc}): {cmd}\n{res.stderr}")
    return res.stdout

def norm_str(val):
    if pd.isna(val):
        return "NOT_CALLED"
    s = str(val).strip()
    return "NOT_CALLED" if s == "" or s.lower() in ["nan", "none", "not_called", "no call"] else s

def parse_pharmcat_tsv(tsv_path):
    """Parse PharmCAT report.tsv into clean dict by gene."""
    calls = {}
    with open(tsv_path, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) >= 3 and parts[0] in TARGET_GENES:
                calls[parts[0]] = {
                    "diplotype": norm_str(parts[1]),
                    "phenotype": norm_str(parts[2]) if len(parts) > 2 else "NOT_CALLED"
                }
    return calls

def is_actionable(gene, pheno):
    p = norm_str(pheno).lower()
    if gene == "CYP2C19":
        return "intermediate" in p or "poor" in p
    elif gene == "SLCO1B1":
        return "decreased" in p or "poor" in p
    elif gene == "ABCG2":
        return "poor" in p
    return False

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
            "diplotype": norm_str(r["Source_Diplotype"]),
            "phenotype": norm_str(r["Phenotype"]),
            "pop": r["Population"],
            "superpop": r["Superpopulation"]
        }

    samples_all = run_cmd(f"bcftools query -l {mode2_vcf}").strip().splitlines()

    test_panels = {
        "Baseline_AMP_Tier1_plus_Statin_Proxies": panels_data["Clinical_Baselines"]["Clinical_AMP_Tier1_plus_Statin_Proxies"],
        "Baseline_Single_Marker_CYP2C19_star2": panels_data["Clinical_Baselines"]["Single_Marker_Top_CYP2C19"],
        "Frontier_k1": panels_data["SAS_Pareto_Frontier"]["k_1"],
        "Frontier_k2": panels_data["SAS_Pareto_Frontier"]["k_2"],
        "Frontier_k3": panels_data["SAS_Pareto_Frontier"]["k_3"],
        "Frontier_k4": panels_data["SAS_Pareto_Frontier"]["k_4"],
        "Frontier_k5": panels_data["SAS_Pareto_Frontier"]["k_5"],
    }

    core_sites_raw = run_cmd(f"bcftools query -f '%CHROM\t%POS\t%REF\t%ALT\n' {mode2_vcf}").strip().splitlines()
    core_sites = [f"{line.split()[0]}:{line.split()[1]}:{line.split()[2]}:{line.split()[3]}" for line in core_sites_raw if line]

    temp_vcf_dir = f"{proc_dir}/temp_panels"
    os.makedirs(temp_vcf_dir, exist_ok=True)
    header_text = run_cmd(f"bcftools view -h {mode2_vcf}")
    sample_count = len(samples_all)

    zero_gt_string = "\t".join(["0|0"] * sample_count)
    one_gt_string = "\t".join(["1|1"] * sample_count)

    eval_rows = []
    failure_records = []

    print("[INFO] Phase 1: Re-calling panels through PharmCAT v3.4.0...")
    for p_name, p_sites in test_panels.items():
        print(f"       * Testing {p_name} ({len(p_sites)} sites)...")
        p_bed = f"{temp_vcf_dir}/{p_name}.bed"
        with open(p_bed, "w") as f_bed:
            for s in p_sites:
                chrom, pos, ref, alt = s.split(":")
                f_bed.write(f"{chrom}\t{int(pos)-1}\t{pos}\n")

        # Protocol 1: Targeted Assay Simulation with GRCh38 functional *1 consensus fix
        p1_vcf = f"{temp_vcf_dir}/{p_name}_p1.vcf.bgz"
        p1_out = f"{temp_vcf_dir}/pcat_out_{p_name}_p1"
        os.makedirs(p1_out, exist_ok=True)

        unselected = [s for s in core_sites if s not in p_sites]
        unsel_vcf = f"{temp_vcf_dir}/{p_name}_unsel_p1.vcf"
        with open(unsel_vcf, "w") as f_out:
            f_out.write(header_text)
            for s in unselected:
                chrom, pos, ref, alt = s.split(":")
                # GRCh38 functional *1 fix: chr10:94842866 (rs3758581) wild-type is ALT G (1|1)
                gt_fill = one_gt_string if "94842866" in pos else zero_gt_string
                f_out.write(f"{chrom}\t{pos}\t.\t{ref}\t{alt}\t100\tPASS\t.\tGT\t{gt_fill}\n")

        run_cmd(f"bgzip -f {unsel_vcf} && bcftools index -f -t {unsel_vcf}.gz")
        sel_vcf = f"{temp_vcf_dir}/{p_name}_sel.vcf.bgz"
        run_cmd(f"bcftools view -R {p_bed} {mode2_vcf} -Oz -o {sel_vcf} && bcftools index -f -t {sel_vcf}")
        run_cmd(f"bcftools concat -a {sel_vcf} {unsel_vcf}.gz | bcftools sort -Oz -o {p1_vcf} && bcftools index -f -t {p1_vcf}")

        run_cmd(
            f"java -Xmx4g -jar {pharmcat_jar} -vcf {p1_vcf} -g CYP2C19,SLCO1B1,ABCG2 -rs CPIC "
            f"-reporterCallsOnlyTsv -bf {p_name}_p1 -o {p1_out}"
        )

        # Protocol 2: Strict Missingness Audit (panel-only VCF)
        p2_vcf = sel_vcf
        p2_out = f"{temp_vcf_dir}/pcat_out_{p_name}_p2"
        os.makedirs(p2_out, exist_ok=True)

        run_cmd(
            f"java -Xmx4g -jar {pharmcat_jar} -vcf {p2_vcf} -g CYP2C19,SLCO1B1,ABCG2 -rs CPIC "
            f"-reporterCallsOnlyTsv -bf {p_name}_p2 -o {p2_out}"
        )

        for proto, p_dir in [("Protocol_1_Assay_Sim", p1_out), ("Protocol_2_Strict_Missing", p2_out)]:
            for tf in glob.glob(f"{p_dir}/*.report.tsv"):
                sid = [s for s in samples_all if s in os.path.basename(tf)][0]
                pcat_calls = parse_pharmcat_tsv(tf)

                for g in TARGET_GENES:
                    truth = truth_map.get((sid, g), {"diplotype": "NOT_CALLED", "phenotype": "NOT_CALLED", "pop": "", "superpop": ""})
                    pred = pcat_calls.get(g, {"diplotype": "NOT_CALLED", "phenotype": "NOT_CALLED"})

                    t_dip, p_dip = truth["diplotype"], pred["diplotype"]
                    t_pheno, p_pheno = truth["phenotype"], pred["phenotype"]

                    dip_match = (t_dip == p_dip) and (p_dip != "NOT_CALLED")
                    pheno_match = (t_pheno == p_pheno) and (p_pheno != "NOT_CALLED")
                    is_uncalled = (p_dip == "NOT_CALLED" or p_pheno == "NOT_CALLED")

                    t_act = is_actionable(g, t_pheno)
                    p_act = is_actionable(g, p_pheno)
                    act_match = (t_act == p_act) and not is_uncalled

                    eval_rows.append({
                        "Panel": p_name, "Protocol": proto, "SampleID": sid,
                        "Superpopulation": truth["superpop"], "Population": truth["pop"],
                        "Gene": g, "Truth_Diplotype": t_dip, "Pred_Diplotype": p_dip,
                        "Truth_Phenotype": t_pheno, "Pred_Phenotype": p_pheno,
                        "Diplotype_Match": dip_match, "Phenotype_Match": pheno_match,
                        "Actionability_Match": act_match, "Is_Uncalled": is_uncalled
                    })

                    # Categorize failure taxonomy for Protocol 1
                    if proto == "Protocol_1_Assay_Sim" and not act_match:
                        fail_type = "Other"
                        if t_act and not p_act:
                            fail_type = "False_Normal_Default"
                        elif ("poor" in t_pheno.lower() and "intermediate" in p_pheno.lower()) or \
                             ("poor" in t_pheno.lower() and "decreased" in p_pheno.lower()):
                            fail_type = "Severity_Shift"
                        elif "rapid" in t_pheno.lower() or "ultrarapid" in t_pheno.lower():
                            fail_type = "Loss_of_Increased_Function"
                        elif "40" in t_dip or "54" in t_dip:
                            fail_type = "Unassigned_Allele_Default"

                        failure_records.append({
                            "Panel": p_name, "SampleID": sid, "Superpopulation": truth["superpop"],
                            "Population": truth["pop"], "Gene": g, "Truth_Diplotype": t_dip,
                            "Pred_Diplotype": p_dip, "Truth_Phenotype": t_pheno,
                            "Pred_Phenotype": p_pheno, "Failure_Mode": fail_type
                        })

    df_eval = pd.DataFrame(eval_rows)
    df_fails = pd.DataFrame(failure_records)
    df_fails.to_csv(f"{out_dir}/miss_rate_audit.tsv", sep="\t", index=False)

    # Concordance table
    summary_rows = []
    for (p_name, proto, sp), grp in df_eval.groupby(["Panel", "Protocol", "Superpopulation"]):
        n = len(grp)
        summary_rows.append({
            "Panel": p_name, "Protocol": proto, "Superpopulation": sp, "Total_Calls": n,
            "Diplotype_Concordance_Pct": round(100.0 * grp["Diplotype_Match"].sum() / n, 2),
            "Phenotype_Concordance_Pct": round(100.0 * grp["Phenotype_Match"].sum() / n, 2),
            "Actionability_Concordance_Pct": round(100.0 * grp["Actionability_Match"].sum() / n, 2),
            "Uncalled_Rate_Pct": round(100.0 * grp["Is_Uncalled"].sum() / n, 2)
        })

    df_summary = pd.DataFrame(summary_rows)
    df_summary.to_csv(f"{out_dir}/panel_concordance_summary.tsv", sep="\t", index=False)

    # Phase-Loss Stress Test
    print("\n[INFO] Phase 2: Auditing phase loss (| -> /) with normalized strings...")
    unphased_out = f"{proc_dir}/pharmcat_full/unphased_audit"
    phase_rows = []
    for tf in glob.glob(f"{unphased_out}/*.report.tsv"):
        sid = [s for s in samples_all if s in os.path.basename(tf)][0]
        unphased_calls = parse_pharmcat_tsv(tf)

        for g in ["CYP2C19", "SLCO1B1"]:
            truth = truth_map.get((sid, g), {"diplotype": "NOT_CALLED", "phenotype": "NOT_CALLED", "superpop": "", "pop": ""})
            pred = unphased_calls.get(g, {"diplotype": "NOT_CALLED", "phenotype": "NOT_CALLED"})

            phased_dip, unphased_dip = truth["diplotype"], pred["diplotype"]
            phased_pheno, unphased_pheno = truth["phenotype"], pred["phenotype"]

            # Evaluate changes only on samples called in phased truth
            dip_change = (phased_dip != unphased_dip) and (phased_dip != "NOT_CALLED")
            pheno_shift = (phased_pheno != unphased_pheno) and (phased_pheno != "NOT_CALLED")
            is_ambig = (" OR " in unphased_dip) or (";" in unphased_dip)

            phase_rows.append({
                "SampleID": sid, "Superpopulation": truth["superpop"], "Population": truth["pop"],
                "Gene": g, "Phased_Diplotype": phased_dip, "Unphased_Diplotype": unphased_dip,
                "Phased_Phenotype": phased_pheno, "Unphased_Phenotype": unphased_pheno,
                "Diplotype_Change": dip_change, "Phase_Induced_Ambiguity": is_ambig,
                "Phenotype_Shift": pheno_shift
            })

    df_phase = pd.DataFrame(phase_rows)
    df_phase.to_csv(f"{out_dir}/phase_stress_test.tsv", sep="\t", index=False)

    phase_summary = []
    for (sp, g), grp in df_phase.groupby(["Superpopulation", "Gene"]):
        n = len(grp)
        phase_summary.append({
            "Superpopulation": sp, "Gene": g, "N_Samples": n,
            "Diplotype_Change_Count": grp["Diplotype_Change"].sum(),
            "Diplotype_Change_Pct": round(100.0 * grp["Diplotype_Change"].sum() / n, 2),
            "Phase_Induced_Ambiguity_Count": grp["Phase_Induced_Ambiguity"].sum(),
            "Phase_Induced_Ambiguity_Pct": round(100.0 * grp["Phase_Induced_Ambiguity"].sum() / n, 2),
            "Phenotype_Shift_Count": grp["Phenotype_Shift"].sum(),
            "Phenotype_Shift_Pct": round(100.0 * grp["Phenotype_Shift"].sum() / n, 2)
        })

    df_phase_summary = pd.DataFrame(phase_summary)
    df_phase_summary.to_csv(f"{out_dir}/phase_stress_test_summary.tsv", sep="\t", index=False)

    print("\n================ PANEL CONCORDANCE SUMMARY (AUDITED) ================")
    print(df_summary[df_summary["Protocol"] == "Protocol_1_Assay_Sim"].to_string(index=False))
    print("\n================ PHASE-LOSS STRESS TEST (AUDITED) ================")
    print(df_phase_summary.to_string(index=False))

if __name__ == "__main__":
    main()
