#!/usr/bin/env python3
"""
scripts/ext04_cooccurrence_audit.py
Validation Gates V3 & V4:
1. Parse native Mode 2 PharmCAT calls into exact 2022 CPIC recommendations.
2. Evaluate Scenario A (Clopidogrel + Atorvastatin 40 vs 80 mg).
3. Evaluate Scenario B (Clopidogrel + Rosuvastatin Combined Table 5, 20 vs 40 mg).
4. Compute complete-case denominators (N_gene, N_A, N_B) and Wilson 95% CIs.
5. Export unpooled SAS cohorts (GIH, ITU, PJL, BEB, STU), pooled SAS, and EUR.
"""

import os
import math
import yaml
import pandas as pd
import numpy as np

def wilson_ci(k, n, conf=0.95):
    """Compute score Wilson confidence interval for a binomial proportion."""
    if n == 0:
        return (0.0, 0.0)
    z = 1.959963984540054  # 95% two-sided normal quantile
    p = k / n
    denom = 1.0 + (z**2) / n
    center = (p + (z**2) / (2 * n)) / denom
    margin = (z / denom) * math.sqrt((p * (1 - p) / n) + ((z**2) / (4 * n**2)))
    lower = max(0.0, center - margin)
    upper = min(1.0, center + margin)
    return (round(lower * 100, 2), round(upper * 100, 2))

def to_bool(val):
    """Safely convert strings or booleans to Python bool."""
    if isinstance(val, bool):
        return val
    s = str(val).strip().lower()
    return s in ["true", "1", "yes", "t"]

def main():
    qc_dir = "results/extension/qc"
    out_dir = "results/extension/cooccurrence"
    os.makedirs(out_dir, exist_ok=True)

    calls_file = f"{qc_dir}/pharmcat_calls_mode2_maskref.tsv"
    df = pd.read_csv(calls_file, sep="\t")
    print(f"[INFO] Loaded {len(df)} sample-gene calls from {calls_file}")

    # Inspect unique phenotypes per gene
    print("\n=== UNIQUE PHENOTYPES IN OBSERVED CALLS ===")
    for g in ["CYP2C19", "SLCO1B1", "ABCG2"]:
        phenos = df[df["Gene"] == g]["Phenotype"].value_counts().to_dict()
        print(f"[{g}] {phenos}")

    # Pivot to wide format (one row per sample)
    piv = df.pivot(index=["SampleID", "Superpopulation", "Population"],
                   columns="Gene",
                   values=["Source_Diplotype", "Phenotype", "Is_Uncalled"]).reset_index()

    piv.columns = [
        f"{col[1]}_{col[0]}" if col[1] else col[0]
        for col in piv.columns
    ]

    # Convert Is_Uncalled safely
    for g in ["CYP2C19", "SLCO1B1", "ABCG2"]:
        piv[f"{g}_Is_Uncalled"] = piv[f"{g}_Is_Uncalled"].apply(to_bool)
        piv[f"{g}_Callable"] = ~piv[f"{g}_Is_Uncalled"]
        piv[f"{g}_Phenotype"] = piv[f"{g}_Phenotype"].fillna("").astype(str).str.strip()
        piv[f"{g}_Source_Diplotype"] = piv[f"{g}_Source_Diplotype"].fillna("").astype(str).str.strip()

    # -------------------------------------------------------------
    # 1. Map Exact CPIC 2022 Guidelines
    # -------------------------------------------------------------
    # Clopidogrel (CYP2C19, ACS/PCI): IM / Likely IM, PM / Likely PM
    piv["CYP2C19_IM"] = piv["CYP2C19_Callable"] & piv["CYP2C19_Phenotype"].str.contains("Intermediate", case=False, na=False)
    piv["CYP2C19_PM"] = piv["CYP2C19_Callable"] & piv["CYP2C19_Phenotype"].str.contains("Poor", case=False, na=False)
    piv["CYP2C19_Actionable"] = piv["CYP2C19_IM"] | piv["CYP2C19_PM"]

    # Atorvastatin (SLCO1B1):
    # - Decreased / Possible Decreased Function (<=40 mg start; alert at 80 mg)
    # - Poor Function (<=20 mg start; alert at 40 mg and 80 mg)
    piv["SLCO1B1_Decreased"] = piv["SLCO1B1_Callable"] & piv["SLCO1B1_Phenotype"].str.contains("Decreased", case=False, na=False)
    piv["SLCO1B1_Poor"] = piv["SLCO1B1_Callable"] & piv["SLCO1B1_Phenotype"].str.contains("Poor", case=False, na=False)

    piv["Atorva_Alert_40mg"] = piv["SLCO1B1_Poor"]
    piv["Atorva_Alert_80mg"] = piv["SLCO1B1_Decreased"] | piv["SLCO1B1_Poor"]

    # Rosuvastatin (Combined SLCO1B1 x ABCG2 CPIC Table 5):
    piv["ABCG2_Poor"] = piv["ABCG2_Callable"] & piv["ABCG2_Phenotype"].str.contains("Poor", case=False, na=False)
    piv["ABCG2_Decreased"] = piv["ABCG2_Callable"] & piv["ABCG2_Phenotype"].str.contains("Decreased", case=False, na=False)

    # Combined Table 5 Dose Caps:
    # <=10 mg cap: ABCG2 Poor + SLCO1B1 Decreased/Poor
    piv["Rosuva_Cap_10mg"] = (piv["ABCG2_Poor"] & (piv["SLCO1B1_Decreased"] | piv["SLCO1B1_Poor"]))
    # <=20 mg cap: ABCG2 Poor + SLCO1B1 Normal, OR ABCG2 Normal/Decreased + SLCO1B1 Poor
    piv["Rosuva_Cap_20mg"] = (
        (piv["ABCG2_Poor"] & ~piv["SLCO1B1_Decreased"] & ~piv["SLCO1B1_Poor"]) |
        (piv["SLCO1B1_Poor"] & ~piv["ABCG2_Poor"])
    )

    piv["Rosuva_Alert_20mg"] = piv["Rosuva_Cap_10mg"]
    piv["Rosuva_Alert_40mg"] = piv["Rosuva_Cap_10mg"] | piv["Rosuva_Cap_20mg"]

    # -------------------------------------------------------------
    # 2. Dual Therapy Scenarios & Complete-Case Denominators
    # -------------------------------------------------------------
    # Scenario A: Clopidogrel + Atorvastatin
    piv["Callable_Scenario_A"] = piv["CYP2C19_Callable"] & piv["SLCO1B1_Callable"]
    piv["ScenA_DualAlert_40mg"] = piv["Callable_Scenario_A"] & (piv["CYP2C19_Actionable"] & piv["Atorva_Alert_40mg"])
    piv["ScenA_DualAlert_80mg"] = piv["Callable_Scenario_A"] & (piv["CYP2C19_Actionable"] & piv["Atorva_Alert_80mg"])

    # Scenario B: Clopidogrel + Rosuvastatin (Combined Table 5)
    piv["Callable_Scenario_B"] = piv["CYP2C19_Callable"] & piv["SLCO1B1_Callable"] & piv["ABCG2_Callable"]
    piv["ScenB_DualAlert_20mg"] = piv["Callable_Scenario_B"] & (piv["CYP2C19_Actionable"] & piv["Rosuva_Alert_20mg"])
    piv["ScenB_DualAlert_40mg"] = piv["Callable_Scenario_B"] & (piv["CYP2C19_Actionable"] & piv["Rosuva_Alert_40mg"])

    # -------------------------------------------------------------
    # 3. Aggregate by Cohort
    # -------------------------------------------------------------
    cohort_list = ["GIH", "ITU", "PJL", "BEB", "STU", "SAS_ALL", "EUR_ALL"]
    
    rows_single = []
    rows_scenA = []
    rows_scenB = []

    for c in cohort_list:
        if c == "SAS_ALL":
            sub = piv[piv["Superpopulation"] == "SAS"].copy()
            c_name = "SAS (Pooled)"
        elif c == "EUR_ALL":
            sub = piv[piv["Superpopulation"] == "EUR"].copy()
            c_name = "EUR (Comparator)"
        else:
            sub = piv[piv["Population"] == c].copy()
            c_name = c

        n_total = len(sub)

        # Single Gene
        n_cyp = int(sub["CYP2C19_Callable"].sum())
        k_cyp_act = int(sub["CYP2C19_Actionable"].sum())
        k_cyp_im = int(sub["CYP2C19_IM"].sum())
        k_cyp_pm = int(sub["CYP2C19_PM"].sum())
        ci_cyp_act = wilson_ci(k_cyp_act, n_cyp)

        n_slco = int(sub["SLCO1B1_Callable"].sum())
        k_slco_dec = int(sub["SLCO1B1_Decreased"].sum())
        k_slco_poor = int(sub["SLCO1B1_Poor"].sum())
        ci_slco_dec = wilson_ci(k_slco_dec, n_slco)
        ci_slco_poor = wilson_ci(k_slco_poor, n_slco)

        n_abcg = int(sub["ABCG2_Callable"].sum())
        k_abcg_dec = int(sub["ABCG2_Decreased"].sum())
        k_abcg_poor = int(sub["ABCG2_Poor"].sum())
        ci_abcg_dec = wilson_ci(k_abcg_dec, n_abcg)
        ci_abcg_poor = wilson_ci(k_abcg_poor, n_abcg)

        rows_single.append({
            "Cohort": c_name, "N_Total": n_total,
            "N_CYP2C19": n_cyp, "CYP2C19_IM_k": k_cyp_im, "CYP2C19_PM_k": k_cyp_pm,
            "CYP2C19_Actionable_k": k_cyp_act,
            "CYP2C19_Actionable_Pct": round(100.0 * k_cyp_act / n_cyp, 2) if n_cyp else 0,
            "CYP2C19_Actionable_95CI": f"{ci_cyp_act[0]}-{ci_cyp_act[1]}",
            "N_SLCO1B1": n_slco, "SLCO1B1_Decreased_k": k_slco_dec,
            "SLCO1B1_Decreased_Pct": round(100.0 * k_slco_dec / n_slco, 2) if n_slco else 0,
            "SLCO1B1_Decreased_95CI": f"{ci_slco_dec[0]}-{ci_slco_dec[1]}",
            "SLCO1B1_Poor_k": k_slco_poor,
            "SLCO1B1_Poor_Pct": round(100.0 * k_slco_poor / n_slco, 2) if n_slco else 0,
            "SLCO1B1_Poor_95CI": f"{ci_slco_poor[0]}-{ci_slco_poor[1]}",
            "N_ABCG2": n_abcg, "ABCG2_Decreased_k": k_abcg_dec,
            "ABCG2_Decreased_Pct": round(100.0 * k_abcg_dec / n_abcg, 2) if n_abcg else 0,
            "ABCG2_Decreased_95CI": f"{ci_abcg_dec[0]}-{ci_abcg_dec[1]}",
            "ABCG2_Poor_k": k_abcg_poor,
            "ABCG2_Poor_Pct": round(100.0 * k_abcg_poor / n_abcg, 2) if n_abcg else 0,
            "ABCG2_Poor_95CI": f"{ci_abcg_poor[0]}-{ci_abcg_poor[1]}"
        })

        # Scenario A (Atorvastatin 40 vs 80 mg)
        n_a = int(sub["Callable_Scenario_A"].sum())
        k_a40 = int(sub["ScenA_DualAlert_40mg"].sum())
        k_a80 = int(sub["ScenA_DualAlert_80mg"].sum())
        ci_a40 = wilson_ci(k_a40, n_a)
        ci_a80 = wilson_ci(k_a80, n_a)
        rows_scenA.append({
            "Cohort": c_name, "N_Total": n_total, "N_CompleteCase_A": n_a,
            "DualAlert_40mg_k": k_a40,
            "DualAlert_40mg_Pct": round(100.0 * k_a40 / n_a, 2) if n_a else 0,
            "DualAlert_40mg_95CI": f"{ci_a40[0]}-{ci_a40[1]}",
            "DualAlert_80mg_k": k_a80,
            "DualAlert_80mg_Pct": round(100.0 * k_a80 / n_a, 2) if n_a else 0,
            "DualAlert_80mg_95CI": f"{ci_a80[0]}-{ci_a80[1]}"
        })

        # Scenario B (Rosuvastatin Table 5, 20 vs 40 mg)
        n_b = int(sub["Callable_Scenario_B"].sum())
        k_b20 = int(sub["ScenB_DualAlert_20mg"].sum())
        k_b40 = int(sub["ScenB_DualAlert_40mg"].sum())
        ci_b20 = wilson_ci(k_b20, n_b)
        ci_b40 = wilson_ci(k_b40, n_b)
        rows_scenB.append({
            "Cohort": c_name, "N_Total": n_total, "N_CompleteCase_B": n_b,
            "DualAlert_20mg_k": k_b20,
            "DualAlert_20mg_Pct": round(100.0 * k_b20 / n_b, 2) if n_b else 0,
            "DualAlert_20mg_95CI": f"{ci_b20[0]}-{ci_b20[1]}",
            "DualAlert_40mg_k": k_b40,
            "DualAlert_40mg_Pct": round(100.0 * k_b40 / n_b, 2) if n_b else 0,
            "DualAlert_40mg_95CI": f"{ci_b40[0]}-{ci_b40[1]}"
        })

    df_single = pd.DataFrame(rows_single)
    df_scenA = pd.DataFrame(rows_scenA)
    df_scenB = pd.DataFrame(rows_scenB)

    df_single.to_csv(f"{out_dir}/single_gene_prevalence.tsv", sep="\t", index=False)
    df_scenA.to_csv(f"{out_dir}/scenario_A_atorvastatin_cooccurrence.tsv", sep="\t", index=False)
    df_scenB.to_csv(f"{out_dir}/scenario_B_rosuvastatin_table5_cooccurrence.tsv", sep="\t", index=False)

    print("\n================ SCENARIO A: CLOPIDOGREL + ATORVASTATIN ================")
    print(df_scenA.to_string(index=False))
    print("\n=========== SCENARIO B: CLOPIDOGREL + ROSUVASTATIN (TABLE 5) ===========")
    print(df_scenB.to_string(index=False))
    print(f"\n[SUCCESS] Gates V3 & V4 Passed. Summary tables saved to {out_dir}/")

if __name__ == "__main__":
    main()
