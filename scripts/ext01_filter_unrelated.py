#!/usr/bin/env python3
"""
scripts/ext01_filter_unrelated.py
Gate V1: Filter 1000 Genomes 30x to the canonical 2,504 unrelated individuals.
Outputs sample lists for bcftools and results/extension/qc/cohort_counts.tsv.
"""

import sys
import os
import yaml
import pandas as pd

def main():
    with open("config/ext_compression.yaml", "r") as f:
        cfg = yaml.safe_load(f)

    panel_path = "data/raw/extension/integrated_call_samples.panel"
    sas_cohorts = cfg["target_populations"]["sas_cohorts"]
    eur_cohorts = cfg["target_populations"]["eur_superpop"]

    if not os.path.exists(panel_path) or os.path.getsize(panel_path) == 0:
        sys.exit(f"[ERROR] {panel_path} is missing or empty. Run Step 1 first.")

    print(f"[INFO] Reading canonical 2,504 panel manifest: {panel_path}")
    df_panel = pd.read_csv(panel_path, sep=r'\s+', engine='python')
    print(f"[INFO] Panel columns: {df_panel.columns.tolist()}")

    # Normalize sample and population column names
    col_map = {}
    for col in df_panel.columns:
        c_low = col.lower()
        if "sample" in c_low or "id" in c_low:
            col_map[col] = "SampleID"
        elif c_low in ["pop", "population"]:
            col_map[col] = "Population"
        elif "super" in c_low:
            col_map[col] = "Superpopulation"
    df_panel = df_panel.rename(columns=col_map)

    # Ensure unique samples and exact count
    df_panel["SampleID"] = df_panel["SampleID"].astype(str).str.strip()
    df_panel = df_panel.drop_duplicates(subset=["SampleID"])
    total_unrelated = len(df_panel)
    print(f"[INFO] Total verified unrelated samples: {total_unrelated}")

    assert total_unrelated == 2504, f"[ERROR] Expected 2504 samples, got {total_unrelated}"

    # Subset SAS and EUR cohorts
    df_sas = df_panel[df_panel["Population"].isin(sas_cohorts)].copy()
    df_eur = df_panel[df_panel["Population"].isin(eur_cohorts)].copy()
    df_all_target = pd.concat([df_sas, df_eur], ignore_index=True)

    print(f"\n[INFO] Unrelated SAS total: {len(df_sas)}")
    for pop in sas_cohorts:
        n = len(df_sas[df_sas["Population"] == pop])
        print(f"       - {pop}: {n}")

    print(f"[INFO] Unrelated EUR total: {len(df_eur)}")
    for pop in eur_cohorts:
        n = len(df_eur[df_eur["Population"] == pop])
        print(f"       - {pop}: {n}")

    # Export sample ID lists for downstream bcftools slicing
    os.makedirs("data/processed/extension", exist_ok=True)
    os.makedirs("results/extension/qc", exist_ok=True)

    df_sas[["SampleID"]].to_csv("data/processed/extension/samples_sas_unrelated.txt", index=False, header=False)
    df_eur[["SampleID"]].to_csv("data/processed/extension/samples_eur_unrelated.txt", index=False, header=False)
    df_all_target[["SampleID"]].to_csv("data/processed/extension/samples_all_target.txt", index=False, header=False)

    # Export cohort counts summary TSV
    counts = []
    for pop in sas_cohorts:
        n = len(df_sas[df_sas["Population"] == pop])
        origin = "Indian-origin" if pop in ["GIH", "ITU"] else "South Asian (regional)"
        counts.append({"Superpopulation": "SAS", "Population": pop, "Origin_Scope": origin, "Unrelated_Count": n})
    counts.append({"Superpopulation": "EUR", "Population": "EUR_ALL", "Origin_Scope": "European Comparator", "Unrelated_Count": len(df_eur)})
    
    summary_df = pd.DataFrame(counts)
    out_tsv = "results/extension/qc/cohort_counts.tsv"
    summary_df.to_csv(out_tsv, sep="\t", index=False)
    print(f"\n[SUCCESS] Gate V1 Passed: Cohort counts written to {out_tsv}")

if __name__ == "__main__":
    main()
