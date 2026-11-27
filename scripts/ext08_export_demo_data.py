#!/usr/bin/env python3
"""
scripts/ext08_export_demo_data.py
Reads frozen ext-v2.0 audited TSV/JSON outputs and exports a single
file://-compatible JavaScript data bundle (demo/data/ext_v2_bundle.js)
containing all 992 real sample states, summary tables, LOCO matrices,
mask audits, and SHA-256 provenance hashes.
"""

import os
import glob
import json
import pandas as pd
import numpy as np

def norm(val):
    if pd.isna(val):
        return ""
    s = str(val).strip()
    return "" if s.lower() in ["nan", "none", "not_called", "no call"] else s

def load_tsv(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Expected audited file not found: {path}")
    return pd.read_csv(path, sep="\t")

def main():
    os.makedirs("demo/data", exist_ok=True)

    # 1. Locate Mode 1 and Mode 2 per-sample call tables
    m2_path = "results/extension/qc/pharmcat_calls_mode2_maskref.tsv"
    m1_candidates = sorted(glob.glob("results/extension/qc/pharmcat_calls_mode1*.tsv"))
    if not m1_candidates:
        raise FileNotFoundError("Could not find pharmcat_calls_mode1*.tsv in results/extension/qc/")
    m1_path = m1_candidates[0]
    print(f"[INFO] Mode 1 calls: {m1_path}")
    print(f"[INFO] Mode 2 calls: {m2_path}")

    df_m1 = load_tsv(m1_path)
    df_m2 = load_tsv(m2_path)

    # Normalize strings
    for df in (df_m1, df_m2):
        df["Source_Diplotype"] = df["Source_Diplotype"].apply(norm)
        df["Phenotype"] = df["Phenotype"].apply(norm)

    # Check if Ambiguous column exists, otherwise infer from ' OR ' / ';'
    def build_call_map(df):
        out = {}
        for _, r in df.iterrows():
            dip = r["Source_Diplotype"]
            pheno = r["Phenotype"]
            is_ambig = bool(r["Is_Ambiguous"]) if "Is_Ambiguous" in df.columns else (" OR " in dip or ";" in dip)
            out[(r["SampleID"], r["Gene"])] = {
                "dip": dip if dip else "no call",
                "pheno": pheno if pheno else "Unassigned / No Call",
                "ambig": is_ambig
            }
        return out

    m1_map = build_call_map(df_m1)
    m2_map = build_call_map(df_m2)

    # 2. Load Phase Stress Test (sample-level)
    df_ph = load_tsv("results/extension/compression/phase_stress_test.tsv")
    ph_map = {}
    for _, r in df_ph.iterrows():
        ph_map[(r["SampleID"], r["Gene"])] = {
            "u_dip": norm(r["Unphased_Diplotype"]) or "no call",
            "u_pheno": norm(r["Unphased_Phenotype"]) or "Unassigned / No Call",
            "dip_chg": bool(r["Diplotype_Change"]),
            "ambig": bool(r["Phase_Induced_Ambiguity"]),
            "shift": bool(r["Phenotype_Shift"])
        }

    # 3. Load Protocol 1 Frontier_k4 mismatches (sample-level)
    df_miss = load_tsv("results/extension/compression/miss_rate_audit.tsv")
    k4_miss = df_miss[df_miss["Panel"] == "Frontier_k4"]
    k4_map = {}
    for _, r in k4_miss.iterrows():
        k4_map[(r["SampleID"], r["Gene"])] = {
            "p_dip": norm(r["Pred_Diplotype"]) or "no call",
            "p_pheno": norm(r["Pred_Phenotype"]) or "Unassigned / No Call",
            "mode": str(r["Failure_Mode"])
        }

    # 4. Build unified 992-genome sample records
    samples_meta = df_m2[["SampleID", "Superpopulation", "Population"]].drop_duplicates()
    pop_order = {"GIH": 0, "ITU": 1, "PJL": 2, "BEB": 3, "STU": 4, "CEU": 5, "FIN": 6, "GBR": 7, "IBS": 8, "TSI": 9}
    samples_meta["pop_rank"] = samples_meta["Population"].map(lambda p: pop_order.get(p, 99))
    samples_meta = samples_meta.sort_values(["pop_rank", "SampleID"])

    valid_phenos = {
        "Normal Metabolizer", "Intermediate Metabolizer", "Poor Metabolizer",
        "Rapid Metabolizer", "Ultrarapid Metabolizer",
        "Normal Function", "Decreased Function", "Poor Function", "Increased Function"
    }

    genomes = []
    for _, r in samples_meta.iterrows():
        sid, sp, pop = r["SampleID"], r["Superpopulation"], r["Population"]

        m1_slco = m1_map.get((sid, "SLCO1B1"), {"dip": "no call", "pheno": "Unassigned / No Call", "ambig": False})
        m2_cyp  = m2_map.get((sid, "CYP2C19"), {"dip": "no call", "pheno": "Unassigned / No Call", "ambig": False})
        m2_slco = m2_map.get((sid, "SLCO1B1"), {"dip": "no call", "pheno": "Unassigned / No Call", "ambig": False})
        m2_abcg = m2_map.get((sid, "ABCG2"),   {"dip": "no call", "pheno": "Unassigned / No Call", "ambig": False})

        cyp_p, slco_p, abcg_p = m2_cyp["pheno"], m2_slco["pheno"], m2_abcg["pheno"]

        # Phenotype callable check (exact ext04 logic)
        cyp_ok  = cyp_p in valid_phenos
        slco_ok = slco_p in valid_phenos
        abcg_ok = abcg_p in valid_phenos
        callable_a = cyp_ok and slco_ok
        callable_b = cyp_ok and slco_ok and abcg_ok

        # Unassigned reason tagging for clear UI inspection
        unassigned_reason = ""
        if not callable_a:
            reasons = []
            if "*40" in m2_cyp["dip"]:
                reasons.append("CYP2C19 *40 (Unassigned function)")
            elif m2_cyp["dip"] == "no call":
                reasons.append("CYP2C19 no call")
            if "*54" in m2_slco["dip"] or "*51" in m2_slco["dip"]:
                reasons.append(f"SLCO1B1 {m2_slco['dip']} (Unassigned function)")
            elif m2_slco["dip"] == "no call":
                reasons.append("SLCO1B1 no call (novel haplotype e.g. rs11045852)")
            elif slco_p in ("Indeterminate", "Possible Decreased Function"):
                reasons.append(f"SLCO1B1 {m2_slco['dip']} ({slco_p})")
            unassigned_reason = "; ".join(reasons) if reasons else "Uncalled / Unassigned phenotype"

        # CPIC 2022 Actionability flags (exact ext04 logic)
        cyp_act = ("intermediate" in cyp_p.lower()) or ("poor" in cyp_p.lower())
        at_40   = "poor" in slco_p.lower()
        at_80   = ("decreased" in slco_p.lower()) or ("poor" in slco_p.lower())
        ab_poor = "poor" in abcg_p.lower()
        ro_20   = ab_poor and at_80
        ro_40   = (ab_poor and not at_80) or (at_40 and not ab_poor) or (ab_poor and at_80)

        # Phase status
        ph_slco = ph_map.get((sid, "SLCO1B1"), {"u_dip": m2_slco["dip"], "u_pheno": slco_p, "dip_chg": False, "ambig": False, "shift": False})
        ph_cyp  = ph_map.get((sid, "CYP2C19"), {"u_dip": m2_cyp["dip"], "u_pheno": cyp_p, "dip_chg": False, "ambig": False, "shift": False})

        # Frontier_k4 mismatch status (worst gene flag for canvas visualization)
        k4_flags = {}
        k4_status = "Concordant"
        for g in ["CYP2C19", "SLCO1B1", "ABCG2"]:
            if (sid, g) in k4_map:
                k4_flags[g] = k4_map[(sid, g)]
        if k4_flags:
            modes = [v["mode"] for v in k4_flags.values()]
            if "False_Normal_Default" in modes:
                k4_status = "False_Normal_Default"
            elif "Severity_Shift" in modes:
                k4_status = "Severity_Shift"
            elif "Unassigned_Allele_Default" in modes:
                k4_status = "Unassigned_Allele_Default"
            elif "Loss_of_Increased_Function" in modes:
                k4_status = "Loss_of_Increased_Function"
            else:
                k4_status = modes[0]

        genomes.append({
            "id": sid,
            "sp": sp,
            "pop": pop,
            "m1_slco_ambig": m1_slco["ambig"],
            "m1_slco_dip": m1_slco["dip"],
            "cyp_dip": m2_cyp["dip"],
            "cyp_p": cyp_p,
            "slco_dip": m2_slco["dip"],
            "slco_p": slco_p,
            "abcg_dip": m2_abcg["dip"],
            "abcg_p": abcg_p,
            "call_a": callable_a,
            "call_b": callable_b,
            "un_reason": unassigned_reason,
            "a40": bool(callable_a and cyp_act and at_40),
            "a80": bool(callable_a and cyp_act and at_80),
            "r20": bool(callable_b and cyp_act and ro_20),
            "r40": bool(callable_b and cyp_act and ro_40),
            "ph_slco_chg": ph_slco["dip_chg"],
            "ph_slco_shift": ph_slco["shift"],
            "ph_slco_ambig": ph_slco["ambig"],
            "ph_slco_udip": ph_slco["u_dip"],
            "ph_slco_up": ph_slco["u_pheno"],
            "ph_cyp_chg": ph_cyp["dip_chg"],
            "k4_st": k4_status,
            "k4_det": k4_flags
        })

    # 5. Load all audited summary tables & manifests
    df_call   = load_tsv("results/extension/qc/pharmcat_callability_audit.tsv")
    df_mask   = load_tsv("results/extension/qc/mask_and_missingness_audit.tsv")
    df_scenA  = load_tsv("results/extension/cooccurrence/scenario_A_atorvastatin_cooccurrence.tsv")
    df_scenB  = load_tsv("results/extension/cooccurrence/scenario_B_rosuvastatin_table5_cooccurrence.tsv")
    df_stats  = load_tsv("results/extension/cooccurrence/cooccurrence_statistical_tests.tsv")
    df_front  = load_tsv("results/extension/compression/sas_greedy_frontier_summary.tsv")
    df_pconc  = load_tsv("results/extension/compression/panel_concordance_summary.tsv")
    df_phsum  = load_tsv("results/extension/compression/phase_stress_test_summary.tsv")
    df_manif  = load_tsv("data/data_manifest_extension.tsv")

    with open("results/extension/compression/selected_panels.json") as f:
        selected_panels = json.load(f)

    # Failure taxonomy summary for Frontier_k4
    k4_tax = k4_miss.groupby(["Superpopulation", "Failure_Mode"]).size().reset_index(name="Count")

    # Compute 5x5 LOCO Jaccard matrix directly
    loco_pops = ["GIH", "ITU", "PJL", "BEB", "STU"]
    loco_matrix = []
    for p1 in loco_pops:
        row = []
        s1 = set(selected_panels["LOCO_Panels"][f"LOCO_Holdout_{p1}"])
        for p2 in loco_pops:
            s2 = set(selected_panels["LOCO_Panels"][f"LOCO_Holdout_{p2}"])
            row.append(round(len(s1 & s2) / len(s1 | s2), 3))
        loco_matrix.append(row)

    bundle = {
        "meta": {
            "release": "ext-v2.0",
            "title": "Decoding the Dose: Tailoring Cardiovascular Pharmacogenomics for South Asian Genomes",
            "parent_unrelated_n": 2504,
            "target_n": len(genomes),
            "sas_n": sum(1 for g in genomes if g["sp"] == "SAS"),
            "eur_n": sum(1 for g in genomes if g["sp"] == "EUR"),
            "sas_pheno_callable_n": sum(1 for g in genomes if g["sp"] == "SAS" and g["call_a"]),
            "eur_pheno_callable_n": sum(1 for g in genomes if g["sp"] == "EUR" and g["call_a"]),
            "pharmcat_version": "v3.4.0",
            "cpic_guideline": "2022 Statin & Clopidogrel",
            "genome_build": "GRCh38"
        },
        "genomes": genomes,
        "callability": df_call.to_dict(orient="records"),
        "mask_audit": df_mask.to_dict(orient="records"),
        "scenario_a": df_scenA.to_dict(orient="records"),
        "scenario_b": df_scenB.to_dict(orient="records"),
        "stat_tests": df_stats.to_dict(orient="records"),
        "frontier": df_front.to_dict(orient="records"),
        "panel_concordance": df_pconc.to_dict(orient="records"),
        "phase_summary": df_phsum.to_dict(orient="records"),
        "k4_taxonomy": k4_tax.to_dict(orient="records"),
        "loco": {
            "pops": loco_pops,
            "matrix": loco_matrix,
            "mean_jaccard": selected_panels.get("LOCO_Mean_Jaccard", 0.8667),
            "panels": selected_panels["LOCO_Panels"],
            "baselines": selected_panels["Clinical_Baselines"]
        },
        "manifest": df_manif.to_dict(orient="records")
    }

    out_js = "demo/data/ext_v2_bundle.js"
    with open(out_js, "w") as f:
        f.write("// Auto-generated from frozen ext-v2.0 audited outputs. Do not edit manually.\n")
        f.write("window.EXT_V2_DATA = ")
        json.dump(bundle, f, separators=(",", ":"))
        f.write(";\n")

    size_kb = os.path.getsize(out_js) / 1024
    print(f"[SUCCESS] Exported {len(genomes)} genomes + all audited tables to {out_js} ({size_kb:.1f} KB)")
    print(f"  - SAS Phenotype-Callable: {bundle['meta']['sas_pheno_callable_n']} / {bundle['meta']['sas_n']}")
    print(f"  - EUR Phenotype-Callable: {bundle['meta']['eur_pheno_callable_n']} / {bundle['meta']['eur_n']}")
    print(f"  - SAS Dual Alert @ 40 mg: {sum(1 for g in genomes if g['sp']=='SAS' and g['a40'])}")
    print(f"  - SAS Dual Alert @ 80 mg: {sum(1 for g in genomes if g['sp']=='SAS' and g['a80'])}")
    print(f"  - SAS Mode 1 SLCO1B1 Ambiguous: {sum(1 for g in genomes if g['sp']=='SAS' and g['m1_slco_ambig'])}")
    print(f"  - SAS Unassigned / Dropped: {sum(1 for g in genomes if g['sp']=='SAS' and not g['call_a'])}")
    print(f"  - SAS Phase SLCO1B1 Diplotype Change / Shift: "
          f"{sum(1 for g in genomes if g['sp']=='SAS' and g['ph_slco_chg'])} / "
          f"{sum(1 for g in genomes if g['sp']=='SAS' and g['ph_slco_shift'])}")
    print(f"  - EUR Phase SLCO1B1 Diplotype Change / Shift: "
          f"{sum(1 for g in genomes if g['sp']=='EUR' and g['ph_slco_chg'])} / "
          f"{sum(1 for g in genomes if g['sp']=='EUR' and g['ph_slco_shift'])}")

if __name__ == "__main__":
    main()
