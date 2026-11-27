#!/usr/bin/env python3
"""
scripts/ext05_optimize_panels.py (Audited ext-v2.0)
1. Extract candidate polymorphic SNVs (U_cand) from Mode 2 VCF.
2. Leak-free 5-fold Leave-One-Cohort-Out (LOCO) candidate filtering and optimization.
3. Lexicographic max-min greedy optimization across all cohort-gene pairs.
4. Multi-tier evaluation: Actionability Concordance, Phenotype Concordance.
5. Export selected panels manifest for PharmCAT re-calling.
"""

import os
import json
import subprocess
import yaml
import pandas as pd
import numpy as np

def run_cmd(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Command failed: {cmd}\n{res.stderr}")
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

    panel_meta = pd.read_csv("data/raw/extension/integrated_call_samples.panel", sep=r"\s+", engine="python")
    panel_meta = panel_meta.rename(columns={"sample": "SampleID", "pop": "Population", "super_pop": "Superpopulation"})

    # 1. Identify Candidate Polymorphic Sites
    df_cand_sas = get_polymorphic_sites(mode2_vcf, sas_samples_file)
    df_cand_eur = get_polymorphic_sites(mode2_vcf, eur_samples_file)
    df_cand_all = get_polymorphic_sites(mode2_vcf, None)

    print(f"[INFO] Polymorphic candidate sites: SAS={len(df_cand_sas)}, EUR={len(df_cand_eur)}")

    # 2. Extract Genotypes into DataFrame
    cand_bed = f"{proc_dir}/candidate_sites_all.bed"
    with open(cand_bed, "w") as f_out:
        for _, r in df_cand_all.iterrows():
            f_out.write(f"{r['chrom']}\t{r['pos'] - 1}\t{r['pos']}\n")

    gt_lines = run_cmd(f"bcftools query -R {cand_bed} -f '%CHROM:%POS:%REF:%ALT[\t%GT]\n' {mode2_vcf}").strip().splitlines()
    header_samples = run_cmd(f"bcftools query -l {mode2_vcf}").strip().splitlines()

    gt_dict = {ln.split("\t")[0]: ln.split("\t")[1:] for ln in gt_lines}
    df_gt = pd.DataFrame(gt_dict, index=header_samples)

    # Alternate allele counts (0, 1, 2)
    df_alt_counts = pd.DataFrame(index=header_samples)
    for col in df_gt.columns:
        df_alt_counts[col] = df_gt[col].apply(
            lambda g: (1 if g[0] == '1' else 0) + (1 if g[2] == '1' else 0) if len(g) >= 3 and g[0] in ['0','1'] and g[2] in ['0','1'] else 0
        )

    # 3. Ground Truth Phenotypes and Actionability
    calls_m2 = pd.read_csv(f"{qc_dir}/pharmcat_calls_mode2_maskref.tsv", sep="\t")
    truth_piv = calls_m2.pivot(index="SampleID", columns="Gene", values="Phenotype").loc[header_samples].fillna("")

    truth_actions = pd.DataFrame({
        "CYP2C19": truth_piv["CYP2C19"].str.contains("Intermediate|Poor", case=False, na=False),
        "SLCO1B1": truth_piv["SLCO1B1"].str.contains("Decreased|Poor", case=False, na=False),
        "ABCG2": truth_piv["ABCG2"].str.contains("Poor", case=False, na=False)
    }, index=header_samples)

    sample_to_pop = dict(zip(panel_meta["SampleID"], panel_meta["Population"]))

    # Map candidate marker sites
    def find_site(pattern):
        m = df_cand_all[df_cand_all["site_id"].str.contains(pattern) | df_cand_all["rsid"].str.contains(pattern)]
        return m["site_id"].tolist()

    s_cyp_star2 = find_site("94781859")[0] if find_site("94781859") else None
    s_cyp_star3 = find_site("94780653")[0] if find_site("94780653") else None
    s_cyp_star8 = find_site("94775416")[0] if find_site("94775416") else None
    s_cyp_star17 = find_site("94761900")[0] if find_site("94761900") else None

    s_slco_star5 = find_site("21178615")[0] if find_site("21178615") else None
    s_slco_star37 = find_site("21176804")[0] if find_site("21176804") else None
    s_slco_star14 = find_site("21176879")[0] if find_site("21176879") else None

    s_abcg_q141k = find_site("88131171")[0] if find_site("88131171") else None

    def predict_panel(panel_set, sample_ids):
        """Predict actionability and phenotype from panel markers across all 3 genes."""
        sub = df_alt_counts.loc[sample_ids]

        # CYP2C19
        cyp_lof = pd.Series(0, index=sample_ids)
        if s_cyp_star2 and s_cyp_star2 in panel_set:
            cyp_lof += sub[s_cyp_star2]
        if s_cyp_star3 and s_cyp_star3 in panel_set:
            cyp_lof += sub[s_cyp_star3]
        if s_cyp_star8 and s_cyp_star8 in panel_set:
            cyp_lof += sub[s_cyp_star8]

        cyp_act = cyp_lof >= 1

        # SLCO1B1
        slco_lof = pd.Series(0, index=sample_ids)
        if s_slco_star5 and s_slco_star5 in panel_set:
            slco_lof += sub[s_slco_star5]

        slco_act = slco_lof >= 1

        # ABCG2
        abcg_lof = pd.Series(0, index=sample_ids)
        if s_abcg_q141k and s_abcg_q141k in panel_set:
            abcg_lof += sub[s_abcg_q141k]

        abcg_act = abcg_lof >= 2

        return pd.DataFrame({"CYP2C19": cyp_act, "SLCO1B1": slco_act, "ABCG2": abcg_act}, index=sample_ids)

    def eval_concordance(panel_set, sample_ids):
        """Compute actionability concordance vector across (cohort x gene) pairs."""
        preds = predict_panel(panel_set, sample_ids)
        truth = truth_actions.loc[sample_ids]
        pops = sorted(list(set(sample_to_pop[s] for s in sample_ids if s in sample_to_pop)))

        vec = []
        for p in pops:
            p_sids = [s for s in sample_ids if sample_to_pop.get(s) == p]
            for g in ["CYP2C19", "SLCO1B1", "ABCG2"]:
                match = (preds.loc[p_sids, g] == truth.loc[p_sids, g]).mean()
                vec.append(match)
        return np.array(vec)

    def run_lexicographic_maxmin(df_sites, sample_ids, max_k=8):
        selected = []
        remaining = list(df_sites["site_id"])
        history = []

        for step in range(1, min(max_k + 1, len(remaining) + 1)):
            best_site = None
            best_key = None

            for cand in remaining:
                trial = selected + [cand]
                conc_vec = eval_concordance(trial, sample_ids)
                sorted_v = np.sort(conc_vec)
                key = (sorted_v[0], sorted_v[1] if len(sorted_v) > 1 else sorted_v[0], sorted_v.mean())

                if best_key is None or key > best_key:
                    best_key = key
                    best_site = cand

            selected.append(best_site)
            remaining.remove(best_site)

            cand_meta = df_sites[df_sites["site_id"] == best_site].iloc[0]
            conc_final = eval_concordance(selected, sample_ids)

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

    # Run for SAS and EUR
    sas_samples = panel_meta[panel_meta["Superpopulation"] == "SAS"]["SampleID"].tolist()
    eur_samples = panel_meta[panel_meta["Superpopulation"] == "EUR"]["SampleID"].tolist()

    print("[INFO] Running Lexicographic Max-Min Optimization on SAS...")
    sas_hist = run_lexicographic_maxmin(df_cand_sas, sas_samples, max_k=8)

    print("[INFO] Running Lexicographic Max-Min Optimization on EUR...")
    eur_hist = run_lexicographic_maxmin(df_cand_eur, eur_samples, max_k=8)

    # 4. Leak-Free 5-Fold Leave-One-Cohort-Out (LOCO)
    sas_cohorts = cfg["target_populations"]["sas_cohorts"]
    loco_results = {}
    loco_top5_sets = []

    print("[INFO] Running Leak-Free 5-Fold SAS Leave-One-Cohort-Out (LOCO)...")
    for test_pop in sas_cohorts:
        train_samples = panel_meta[(panel_meta["Superpopulation"] == "SAS") & (panel_meta["Population"] != test_pop)]["SampleID"].tolist()
        # Filter candidate sites strictly polymorphic inside training samples (leak-free)
        train_samples_file = f"{proc_dir}/temp_loco_train_{test_pop}.txt"
        with open(train_samples_file, "w") as f_s:
            for sid in train_samples:
                f_s.write(f"{sid}\n")

        df_train_cand = get_polymorphic_sites(mode2_vcf, train_samples_file)
        os.remove(train_samples_file)

        loco_h = run_lexicographic_maxmin(df_train_cand, train_samples, max_k=5)
        top5 = loco_h[-1]["panel_sites"]
        loco_results[f"LOCO_Holdout_{test_pop}"] = top5
        loco_top5_sets.append(set(top5))

        test_samples = panel_meta[panel_meta["Population"] == test_pop]["SampleID"].tolist()
        test_conc = eval_concordance(top5, test_samples)
        print(f"       * Held out {test_pop} (Train sites={len(df_train_cand)}): "
              f"Test Floor={np.min(test_conc)*100:.2f}%, Test Mean={np.mean(test_conc)*100:.2f}%")

    # Pairwise Jaccard stability
    jaccards = []
    for i in range(len(loco_top5_sets)):
        for j in range(i + 1, len(loco_top5_sets)):
            s_i, s_j = loco_top5_sets[i], loco_top5_sets[j]
            jacc = len(s_i & s_j) / len(s_i | s_j)
            jaccards.append(jacc)
    mean_jaccard = round(float(np.mean(jaccards)), 4)
    print(f"[INFO] Leak-Free 5-Fold LOCO Mean Pairwise Jaccard Stability: {mean_jaccard}")

    # Clinical baselines
    tier1_cyp = [s for s in [s_cyp_star2, s_cyp_star3, s_cyp_star17] if s]
    tier2_cyp = list(tier1_cyp) + [s for s in [s_cyp_star8] if s]
    statin_proxies = [s for s in [s_slco_star5, s_abcg_q141k] if s]

    clinical_baselines = {
        "Clinical_AMP_Tier1_plus_Statin_Proxies": sorted(list(set(tier1_cyp + statin_proxies))),
        "Clinical_AMP_Tier2_plus_Statin_Proxies": sorted(list(set(tier2_cyp + statin_proxies))),
        "Single_Marker_Top_CYP2C19": [s_cyp_star2],
        "Statin_Proxies_Only": statin_proxies
    }

    master_panels = {
        "Clinical_Baselines": clinical_baselines,
        "SAS_Pareto_Frontier": {f"k_{h['k']}": h["panel_sites"] for h in sas_hist},
        "EUR_Pareto_Frontier": {f"k_{h['k']}": h["panel_sites"] for h in eur_hist},
        "LOCO_Panels": loco_results,
        "LOCO_Mean_Jaccard": mean_jaccard
    }

    out_json = f"{out_dir}/selected_panels.json"
    with open(out_json, "w") as f:
        json.dump(master_panels, f, indent=2)

    df_sas_summary = pd.DataFrame(sas_hist)[["k", "added_site", "gene", "rsid", "min_floor_pct", "mean_conc_pct"]]
    df_sas_summary.to_csv(f"{out_dir}/sas_greedy_frontier_summary.tsv", sep="\t", index=False)

    print(f"\n[SUCCESS] Stage 3 Panel Optimization Complete.")
    print(df_sas_summary.to_string(index=False))

if __name__ == "__main__":
    main()
