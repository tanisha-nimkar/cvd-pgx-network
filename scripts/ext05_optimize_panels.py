#!/usr/bin/env python3
"""
scripts/ext05_optimize_panels.py
Validation Gates V5 & V6:
1. Extract candidate polymorphic SNVs (U_cand) from Mode 2 VCF for each training split.
2. Implement true lexicographic max-min greedy optimization across genes and cohorts.
3. Compute Pareto frontiers for:
   - Full SAS
   - 5-fold SAS Leave-One-Cohort-Out (LOCO)
   - EUR comparator
4. Map official AMP Tier 1/2 (CYP2C19) and single-SNP statin baselines.
5. Export selected panel manifests for official PharmCAT re-calling in ext06.
"""

import sys
import os
import json
import subprocess
import yaml
import pandas as pd
import numpy as np

def run_cmd(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[ERROR] {cmd}\n{res.stderr}")
        sys.exit(1)
    return res.stdout

def get_polymorphic_sites(vcf_path, sample_file=None):
    """Extract polymorphic sites with MAF > 0 inside the specified samples."""
    sub_flag = f"-S {sample_file}" if sample_file else ""
    cmd = (
        f"bcftools view {sub_flag} -c 1:minor {vcf_path} | "
        f"bcftools query -f '%CHROM\t%POS\t%ID\t%REF\t%ALT\t%INFO/PX\n'"
    )
    lines = run_cmd(cmd).strip().splitlines()
    sites = []
    for line in lines:
        if not line:
            continue
        chrom, pos, rsid, ref, alt, px = line.split("\t")
        gene = px.split(",")[0].strip()
        if gene in ["CYP2C19", "SLCO1B1", "ABCG2"]:
            sites.append({
                "site_id": f"{chrom}:{pos}:{ref}:{alt}",
                "chrom": chrom,
                "pos": int(pos),
                "rsid": rsid if rsid != "." else f"{chrom}:{pos}",
                "ref": ref,
                "alt": alt,
                "gene": gene
            })
    return pd.DataFrame(sites)

def main():
    with open("config/ext_compression.yaml", "r") as f:
        cfg = yaml.safe_load(f)

    proc_dir = "data/processed/extension"
    qc_dir = "results/extension/qc"
    out_dir = "results/extension/compression"
    os.makedirs(out_dir, exist_ok=True)

    mode2_vcf = f"{proc_dir}/full_mode2_maskref.vcf.bgz"
    sas_samples_file = f"{proc_dir}/samples_sas_unrelated.txt"
    eur_samples_file = f"{proc_dir}/samples_eur_unrelated.txt"

    # Load sample metadata
    panel = pd.read_csv("data/raw/extension/integrated_call_samples.panel", sep=r"\s+", engine="python")
    panel = panel.rename(columns={"sample": "SampleID", "pop": "Population", "super_pop": "Superpopulation"})

    # 1. Identify Candidate Polymorphic Sites
    df_cand_sas = get_polymorphic_sites(mode2_vcf, sas_samples_file)
    df_cand_eur = get_polymorphic_sites(mode2_vcf, eur_samples_file)
    df_cand_all = get_polymorphic_sites(mode2_vcf, None)

    print(f"[INFO] Polymorphic candidate sites in Mode 2:")
    print(f"       - SAS (U_cand_SAS): {len(df_cand_sas)} sites")
    for g, count in df_cand_sas["gene"].value_counts().items():
        print(f"         * {g}: {count}")
    print(f"       - EUR (U_cand_EUR): {len(df_cand_eur)} sites")

    # 2. Extract Genotypes into DataFrame
    cand_bed = f"{proc_dir}/candidate_sites_all.bed"
    with open(cand_bed, "w") as f_out:
        for _, r in df_cand_all.iterrows():
            f_out.write(f"{r['chrom']}\t{r['pos'] - 1}\t{r['pos']}\n")

    gt_lines = run_cmd(f"bcftools query -R {cand_bed} -f '%CHROM:%POS:%REF:%ALT[\t%GT]\n' {mode2_vcf}").strip().splitlines()
    header_samples = run_cmd(f"bcftools query -l {mode2_vcf}").strip().splitlines()

    gt_dict = {}
    for line in gt_lines:
        parts = line.split("\t")
        gt_dict[parts[0]] = parts[1:]
    df_gt = pd.DataFrame(gt_dict, index=header_samples)

    # Convert phased genotypes to numeric alternate allele counts (0, 1, 2)
    df_alt_counts = pd.DataFrame(index=header_samples)
    for col in df_gt.columns:
        df_alt_counts[col] = df_gt[col].apply(
            lambda g: (1 if g[0] == '1' else 0) + (1 if g[2] == '1' else 0) if len(g) >= 3 and g[0] in ['0','1'] and g[2] in ['0','1'] else 0
        )

    # 3. Mode 2 Ground Truth Recommendations
    calls_m2 = pd.read_csv(f"{qc_dir}/pharmcat_calls_mode2_maskref.tsv", sep="\t")
    truth_piv = calls_m2.pivot(index="SampleID", columns="Gene", values="Phenotype").loc[header_samples]

    # Ground truth actionability flags
    truth_cyp_act = truth_piv["CYP2C19"].str.contains("Intermediate|Poor", case=False, na=False)
    truth_slco_act = truth_piv["SLCO1B1"].str.contains("Decreased|Poor", case=False, na=False)
    truth_abcg_act = truth_piv["ABCG2"].str.contains("Poor", case=False, na=False)

    truth_actions = pd.DataFrame({
        "CYP2C19": truth_cyp_act,
        "SLCO1B1": truth_slco_act,
        "ABCG2": truth_abcg_act
    }, index=header_samples)

    # Sample cohort mapping
    sample_to_pop = dict(zip(panel["SampleID"], panel["Population"]))

    # Key site IDs
    site_cyp_star2 = [s for s in df_cand_all["site_id"] if "94781859" in s or "rs4244285" in s]
    site_cyp_star3 = [s for s in df_cand_all["site_id"] if "94780653" in s or "rs4986893" in s]
    site_cyp_star17 = [s for s in df_cand_all["site_id"] if "94761900" in s or "rs12248560" in s]

    site_slco_star5 = [s for s in df_cand_all["site_id"] if "21178615" in s or "rs4149056" in s]
    site_slco_star37 = [s for s in df_cand_all["site_id"] if "21176804" in s or "rs2306283" in s]

    site_abcg_q141k = [s for s in df_cand_all["site_id"] if "88131171" in s or "rs2231142" in s]

    def predict_actions(panel_set, sample_ids):
        """Simulate Protocol 1 (0/0 reference default) CPIC recommendation actions."""
        sub_alts = df_alt_counts.loc[sample_ids]
        n_samples = len(sample_ids)

        # ABCG2: Q141K homozygotes (alt count == 2) -> Poor Function
        if site_abcg_q141k and site_abcg_q141k[0] in panel_set:
            abcg_pred = sub_alts[site_abcg_q141k[0]] == 2
        else:
            abcg_pred = pd.Series(False, index=sample_ids)

        # SLCO1B1: c.521T>C (rs4149056) carriers (alt count >= 1) -> Decreased or Poor
        if site_slco_star5 and site_slco_star5[0] in panel_set:
            slco_pred = sub_alts[site_slco_star5[0]] >= 1
        else:
            slco_pred = pd.Series(False, index=sample_ids)

        # CYP2C19: *2 or *3 carriers -> IM or PM
        has_star2 = (site_cyp_star2 and site_cyp_star2[0] in panel_set)
        has_star3 = (site_cyp_star3 and site_cyp_star3[0] in panel_set)

        if has_star2 and has_star3:
            cyp_pred = (sub_alts[site_cyp_star2[0]] >= 1) | (sub_alts[site_cyp_star3[0]] >= 1)
        elif has_star2:
            cyp_pred = sub_alts[site_cyp_star2[0]] >= 1
        elif has_star3:
            cyp_pred = sub_alts[site_cyp_star3[0]] >= 1
        else:
            cyp_pred = pd.Series(False, index=sample_ids)

        return pd.DataFrame({
            "CYP2C19": cyp_pred,
            "SLCO1B1": slco_pred,
            "ABCG2": abcg_pred
        }, index=sample_ids)

    def evaluate_panel_concordance(panel_set, sample_ids):
        """Compute recommendation concordance vector across all (cohort x gene) pairs."""
        preds = predict_actions(panel_set, sample_ids)
        truth = truth_actions.loc[sample_ids]

        # Identify cohorts in this sample set
        pops = sorted(list(set(sample_to_pop[sid] for sid in sample_ids if sid in sample_to_pop)))
        conc_vector = []

        for p in pops:
            p_sids = [sid for sid in sample_ids if sample_to_pop.get(sid) == p]
            if not p_sids:
                continue
            for g in ["CYP2C19", "SLCO1B1", "ABCG2"]:
                match = (preds.loc[p_sids, g] == truth.loc[p_sids, g]).mean()
                conc_vector.append(match)

        return np.array(conc_vector)

    def run_lexicographic_maxmin(df_train_sites, train_sample_ids, max_k=10):
        selected = []
        remaining = list(df_train_sites["site_id"])
        history = []

        for step in range(1, min(max_k + 1, len(remaining) + 1)):
            best_site = None
            best_key = None  # Tuple for lexicographic comparison: (min_floor, 2nd_min, mean_conc)

            for cand in remaining:
                trial_set = selected + [cand]
                conc_vec = evaluate_panel_concordance(trial_set, train_sample_ids)
                sorted_conc = np.sort(conc_vec)
                min_floor = sorted_conc[0]
                second_floor = sorted_conc[1] if len(sorted_conc) > 1 else min_floor
                mean_conc = sorted_conc.mean()

                candidate_key = (min_floor, second_floor, mean_conc)

                if best_key is None or candidate_key > best_key:
                    best_key = candidate_key
                    best_site = cand

            selected.append(best_site)
            remaining.remove(best_site)

            cand_meta = df_train_sites[df_train_sites["site_id"] == best_site].iloc[0]
            conc_final = evaluate_panel_concordance(selected, train_sample_ids)

            history.append({
                "k": step,
                "added_site": best_site,
                "gene": cand_meta["gene"],
                "rsid": cand_meta["rsid"],
                "min_floor_pct": round(float(np.min(conc_final)) * 100, 2),
                "mean_conc_pct": round(float(np.mean(conc_final)) * 100, 2),
                "panel_sites": list(selected)
            })

        return history

    # 4. Map Clinical Standard Baselines
    tier1_cyp = [s for s in (site_cyp_star2 + site_cyp_star3 + site_cyp_star17) if s]
    tier2_cyp = list(tier1_cyp)
    for marker in ["rs28399504", "rs72558184", "rs72558186", "rs41291556"]:
        tier2_cyp.extend([s for s in df_cand_all["site_id"] if marker in s])
    tier2_cyp = sorted(list(set(tier2_cyp)))

    clinical_panels = {
        "Clinical_AMP_Tier1_plus_Statin_Proxies": sorted(list(set(tier1_cyp + site_slco_star5 + site_abcg_q141k))),
        "Clinical_AMP_Tier2_plus_Statin_Proxies": sorted(list(set(tier2_cyp + site_slco_star5 + site_abcg_q141k))),
        "Single_Marker_Top_CYP2C19": site_cyp_star2[:1],
        "Statin_Proxies_Only": sorted(list(set(site_slco_star5 + site_abcg_q141k)))
    }

    print(f"\n[INFO] Mapped Clinical Baselines:")
    for b_name, b_sites in clinical_panels.items():
        print(f"       - {b_name}: {b_sites}")

    # 5. Run Lexicographic Max-Min Optimization
    sas_samples = panel[panel["Superpopulation"] == "SAS"]["SampleID"].tolist()
    eur_samples = panel[panel["Superpopulation"] == "EUR"]["SampleID"].tolist()

    print(f"\n[INFO] Running Lexicographic Max-Min Optimization on SAS (N={len(sas_samples)})...")
    sas_history = run_lexicographic_maxmin(df_cand_sas, sas_samples, max_k=min(8, len(df_cand_sas)))

    print(f"[INFO] Running Lexicographic Max-Min Optimization on EUR (N={len(eur_samples)})...")
    eur_history = run_lexicographic_maxmin(df_cand_eur, eur_samples, max_k=min(8, len(df_cand_eur)))

    # 6. 5-Fold SAS Leave-One-Cohort-Out (LOCO)
    sas_cohorts = cfg["target_populations"]["sas_cohorts"]
    loco_results = {}
    print(f"\n[INFO] Running 5-fold SAS Leave-One-Cohort-Out (LOCO)...")
    for test_pop in sas_cohorts:
        train_samples = panel[(panel["Superpopulation"] == "SAS") & (panel["Population"] != test_pop)]["SampleID"].tolist()
        loco_hist = run_lexicographic_maxmin(df_cand_sas, train_samples, max_k=5)
        top5_sites = loco_hist[-1]["panel_sites"]
        loco_results[f"LOCO_Holdout_{test_pop}"] = top5_sites
        print(f"       * Held out {test_pop}: Top-5 sites = {top5_sites}")

    # Compile master panels dictionary
    master_panels = {
        "Clinical_Baselines": clinical_panels,
        "SAS_Pareto_Frontier": {f"k_{h['k']}": h["panel_sites"] for h in sas_history},
        "EUR_Pareto_Frontier": {f"k_{h['k']}": h["panel_sites"] for h in eur_history},
        "LOCO_Panels": loco_results
    }

    out_json = f"{out_dir}/selected_panels.json"
    with open(out_json, "w") as f:
        json.dump(master_panels, f, indent=2)

    df_sas_summary = pd.DataFrame(sas_history)[["k", "added_site", "gene", "rsid", "min_floor_pct", "mean_conc_pct"]]
    df_sas_summary.to_csv(f"{out_dir}/sas_greedy_frontier_summary.tsv", sep="\t", index=False)

    print(f"\n[SUCCESS] Stage 3 Panel Optimization Complete.")
    print(f"          - Master Panels JSON: {out_json}")
    print(f"          - SAS Frontier Summary:\n{df_sas_summary.to_string(index=False)}")

if __name__ == "__main__":
    main()
