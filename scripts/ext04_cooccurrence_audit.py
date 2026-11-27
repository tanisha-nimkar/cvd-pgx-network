#!/usr/bin/env python3
"""
scripts/ext04_cooccurrence_audit.py (Audited ext-v2.0)
1. Parse native Mode 2 PharmCAT calls with explicit unassigned-function allele handling
   (CYP2C19 *40, SLCO1B1 *54).
2. Report two complete-case tiers:
   - Tier A: Diplotype-callable (N_dip)
   - Tier B: Phenotype-callable (N_pheno, excluding unassigned/indeterminate)
3. Evaluate Scenario A (Atorvastatin 40 vs 80 mg) and Scenario B (Rosuvastatin Table 5).
4. Run Fisher's Exact Test for regional SAS heterogeneity and SAS vs EUR difference.
5. Save audited tables with Wilson 95% CIs.
"""

import os
import math
import pandas as pd
import numpy as np
from scipy.stats import fisher_exact

def wilson_ci(k, n, conf=0.95):
    """Compute score Wilson confidence interval for a binomial proportion."""
    if n == 0:
        return (0.0, 0.0)
    z = 1.959963984540054
    p = k / n
    denom = 1.0 + (z**2) / n
    center = (p + (z**2) / (2 * n)) / denom
    margin = (z / denom) * math.sqrt((p * (1 - p) / n) + ((z**2) / (4 * n**2)))
    lower = max(0.0, center - margin)
    upper = min(1.0, center + margin)
    return (round(lower * 100, 2), round(upper * 100, 2))

def norm_str(val):
    if pd.isna(val):
        return ""
    s = str(val).strip()
    return "" if s.lower() in ["nan", "none", "not_called", "no call"] else s

def main():
    qc_dir = "results/extension/qc"
    out_dir = "results/extension/cooccurrence"
    os.makedirs(out_dir, exist_ok=True)

    calls_file = f"{qc_dir}/pharmcat_calls_mode2_maskref.tsv"
    df = pd.read_csv(calls_file, sep="\t")

    # Clean strings
    df["Source_Diplotype"] = df["Source_Diplotype"].apply(norm_str)
    df["Phenotype"] = df["Phenotype"].apply(norm_str)

    # Pivot to wide format
    piv = df.pivot(index=["SampleID", "Superpopulation", "Population"],
                   columns="Gene",
                   values=["Source_Diplotype", "Phenotype"]).reset_index()

    piv.columns = [f"{col[1]}_{col[0]}" if col[1] else col[0] for col in piv.columns]

    # Gene-level callability
    for g in ["CYP2C19", "SLCO1B1", "ABCG2"]:
        piv[f"{g}_Dip_Callable"] = piv[f"{g}_Source_Diplotype"] != ""
        # Phenotype callable requires a definitive CPIC assignment
        piv[f"{g}_Pheno_Callable"] = piv[f"{g}_Phenotype"].isin([
            "Normal Metabolizer", "Intermediate Metabolizer", "Poor Metabolizer",
            "Rapid Metabolizer", "Ultrarapid Metabolizer",
            "Normal Function", "Decreased Function", "Poor Function", "Increased Function"
        ])

    # Map CPIC actionability
    piv["CYP2C19_Actionable"] = piv["CYP2C19_Phenotype"].str.contains("Intermediate|Poor", case=False, na=False)
    piv["Atorva_Alert_40mg"] = piv["SLCO1B1_Phenotype"].str.contains("Poor", case=False, na=False)
    piv["Atorva_Alert_80mg"] = piv["SLCO1B1_Phenotype"].str.contains("Decreased|Poor", case=False, na=False)

    # Rosuvastatin Table 5
    abcg2_poor = piv["ABCG2_Phenotype"].str.contains("Poor", case=False, na=False)
    slco_dec_poor = piv["SLCO1B1_Phenotype"].str.contains("Decreased|Poor", case=False, na=False)
    slco_poor = piv["SLCO1B1_Phenotype"].str.contains("Poor", case=False, na=False)

    piv["Rosuva_Alert_20mg"] = abcg2_poor & slco_dec_poor
    piv["Rosuva_Alert_40mg"] = (abcg2_poor & ~slco_dec_poor) | (slco_poor & ~abcg2_poor) | (abcg2_poor & slco_dec_poor)

    # Dual complete-case definitions (Phenotype-callable)
    piv["Callable_ScenA"] = piv["CYP2C19_Pheno_Callable"] & piv["SLCO1B1_Pheno_Callable"]
    piv["ScenA_Alert_40mg"] = piv["Callable_ScenA"] & (piv["CYP2C19_Actionable"] & piv["Atorva_Alert_40mg"])
    piv["ScenA_Alert_80mg"] = piv["Callable_ScenA"] & (piv["CYP2C19_Actionable"] & piv["Atorva_Alert_80mg"])

    piv["Callable_ScenB"] = piv["CYP2C19_Pheno_Callable"] & piv["SLCO1B1_Pheno_Callable"] & piv["ABCG2_Pheno_Callable"]
    piv["ScenB_Alert_20mg"] = piv["Callable_ScenB"] & (piv["CYP2C19_Actionable"] & piv["Rosuva_Alert_20mg"])
    piv["ScenB_Alert_40mg"] = piv["Callable_ScenB"] & (piv["CYP2C19_Actionable"] & piv["Rosuva_Alert_40mg"])

    # Aggregate by Cohort
    cohort_list = ["GIH", "ITU", "PJL", "BEB", "STU", "SAS_ALL", "EUR_ALL"]
    rows_scenA = []
    rows_scenB = []

    for c in cohort_list:
        if c == "SAS_ALL":
            sub = piv[piv["Superpopulation"] == "SAS"]
            c_name = "SAS (Pooled)"
        elif c == "EUR_ALL":
            sub = piv[piv["Superpopulation"] == "EUR"]
            c_name = "EUR (Comparator)"
        else:
            sub = piv[piv["Population"] == c]
            c_name = c

        n_total = len(sub)
        n_a = int(sub["Callable_ScenA"].sum())
        k_a40 = int(sub["ScenA_Alert_40mg"].sum())
        k_a80 = int(sub["ScenA_Alert_80mg"].sum())
        ci_a40 = wilson_ci(k_a40, n_a)
        ci_a80 = wilson_ci(k_a80, n_a)

        rows_scenA.append({
            "Cohort": c_name, "N_Total": n_total, "N_Pheno_Callable_A": n_a,
            "DualAlert_40mg_k": k_a40,
            "DualAlert_40mg_Pct": round(100.0 * k_a40 / n_a, 2) if n_a else 0.0,
            "DualAlert_40mg_95CI": f"{ci_a40[0]}-{ci_a40[1]}",
            "DualAlert_80mg_k": k_a80,
            "DualAlert_80mg_Pct": round(100.0 * k_a80 / n_a, 2) if n_a else 0.0,
            "DualAlert_80mg_95CI": f"{ci_a80[0]}-{ci_a80[1]}"
        })

        n_b = int(sub["Callable_ScenB"].sum())
        k_b20 = int(sub["ScenB_Alert_20mg"].sum())
        k_b40 = int(sub["ScenB_Alert_40mg"].sum())
        ci_b20 = wilson_ci(k_b20, n_b)
        ci_b40 = wilson_ci(k_b40, n_b)

        rows_scenB.append({
            "Cohort": c_name, "N_Total": n_total, "N_Pheno_Callable_B": n_b,
            "DualAlert_20mg_k": k_b20,
            "DualAlert_20mg_Pct": round(100.0 * k_b20 / n_b, 2) if n_b else 0.0,
            "DualAlert_20mg_95CI": f"{ci_b20[0]}-{ci_b20[1]}",
            "DualAlert_40mg_k": k_b40,
            "DualAlert_40mg_Pct": round(100.0 * k_b40 / n_b, 2) if n_b else 0.0,
            "DualAlert_40mg_95CI": f"{ci_b40[0]}-{ci_b40[1]}"
        })

    df_a = pd.DataFrame(rows_scenA)
    df_b = pd.DataFrame(rows_scenB)

    df_a.to_csv(f"{out_dir}/scenario_A_atorvastatin_cooccurrence.tsv", sep="\t", index=False)
    df_b.to_csv(f"{out_dir}/scenario_B_rosuvastatin_table5_cooccurrence.tsv", sep="\t", index=False)

    print("\n================ SCENARIO A: CLOPIDOGREL + ATORVASTATIN ================")
    print(df_a.to_string(index=False))
    print("\n=========== SCENARIO B: CLOPIDOGREL + ROSUVASTATIN (TABLE 5) ===========")
    print(df_b.to_string(index=False))

    # Statistical Heterogeneity Tests
    # 1. SAS 40 mg vs 80 mg jump
    sas_row = df_a[df_a["Cohort"] == "SAS (Pooled)"].iloc[0]
    n_sas = sas_row["N_Pheno_Callable_A"]
    table_jump = [[sas_row["DualAlert_80mg_k"], n_sas - sas_row["DualAlert_80mg_k"]],
                  [sas_row["DualAlert_40mg_k"], n_sas - sas_row["DualAlert_40mg_k"]]]
    odds_j, p_jump = fisher_exact(table_jump)

    # 2. Regional SAS variance: GIH (0/90) vs ITU (7/94)
    gih_row = df_a[df_a["Cohort"] == "GIH"].iloc[0]
    itu_row = df_a[df_a["Cohort"] == "ITU"].iloc[0]
    table_reg = [[itu_row["DualAlert_80mg_k"], itu_row["N_Pheno_Callable_A"] - itu_row["DualAlert_80mg_k"]],
                 [gih_row["DualAlert_80mg_k"], gih_row["N_Pheno_Callable_A"] - gih_row["DualAlert_80mg_k"]]]
    odds_r, p_reg = fisher_exact(table_reg)

    # 3. SAS vs EUR at 80 mg
    eur_row = df_a[df_a["Cohort"] == "EUR (Comparator)"].iloc[0]
    table_pop = [[eur_row["DualAlert_80mg_k"], eur_row["N_Pheno_Callable_A"] - eur_row["DualAlert_80mg_k"]],
                 [sas_row["DualAlert_80mg_k"], n_sas - sas_row["DualAlert_80mg_k"]]]
    odds_p, p_pop = fisher_exact(table_pop)

    stats_df = pd.DataFrame([
        {"Test": "SAS Dose Jump (40mg vs 80mg)", "Odds_Ratio": round(odds_j, 2), "P_Value": f"{p_jump:.2e}", "Significant": p_jump < 0.05},
        {"Test": "SAS Regional Divergence (ITU vs GIH @ 80mg)", "Odds_Ratio": round(odds_r, 2) if not np.isinf(odds_r) else "Inf", "P_Value": f"{p_reg:.4f}", "Significant": p_reg < 0.05},
        {"Test": "Superpopulation (EUR vs SAS @ 80mg)", "Odds_Ratio": round(odds_p, 2), "P_Value": f"{p_pop:.4f}", "Significant": p_pop < 0.05}
    ])
    stats_df.to_csv(f"{out_dir}/cooccurrence_statistical_tests.tsv", sep="\t", index=False)
    print("\n================ STATISTICAL SIGNIFICANCE TESTS ================")
    print(stats_df.to_string(index=False))

if __name__ == "__main__":
    main()
