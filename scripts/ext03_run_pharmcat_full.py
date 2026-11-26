#!/usr/bin/env python3
"""
scripts/ext03_run_pharmcat_full.py
Stage 1 (Final Script):
1. Run PharmCAT v3.4.0 (Matcher + Phenotyper + Reporter, CPIC only, JSON + TSV)
   on Mode 1 (Strict No-Call) and Mode 2 (Regionally Mask-Verified Reference).
2. Run separate Matcher-only (-matcher -ma) audit on Mode 1 and Mode 2 to quantify
   total candidate diplotypes per sample and gene.
3. Export consolidated call tables, callability audit, and Mode 1 vs. Mode 2
   concordance table.
"""

import sys
import os
import glob
import json
import time
import subprocess
import yaml
import pandas as pd

TARGET_GENES = ["CYP2C19", "SLCO1B1", "ABCG2"]


def run_cmd(cmd, desc=""):
    t0 = time.time()
    if desc:
        print(f"[EXEC] {desc}")
    print(f"       $ {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    elapsed = time.time() - t0
    if res.returncode != 0:
        print(f"[ERROR] Command failed ({res.returncode}) after {elapsed:.1f}s")
        print(f"STDOUT:\n{res.stdout[-2000:]}")
        print(f"STDERR:\n{res.stderr[-2000:]}")
        sys.exit(1)
    print(f"[DONE] {desc} ({elapsed:.1f}s)")
    return res.stdout


def extract_sample_id(filepath, valid_samples):
    """Extract canonical 1000G sample ID from PharmCAT output filename."""
    fname = os.path.basename(filepath)
    for token in fname.replace("_", ".").split("."):
        if token in valid_samples:
            return token
    # Fallback: check substring match
    for sid in valid_samples:
        if sid in fname:
            return sid
    return None


def parse_calls_tsv(tsv_path):
    """Parse PharmCAT -reporterCallsOnlyTsv file, skipping metadata lines."""
    with open(tsv_path, "r") as f:
        lines = f.readlines()

    header_idx = None
    for idx, line in enumerate(lines):
        if line.startswith("Gene\t"):
            header_idx = idx
            break

    if header_idx is None:
        return pd.DataFrame()

    header = [c.strip() for c in lines[header_idx].rstrip("\n").split("\t")]
    rows = []
    for line in lines[header_idx + 1:]:
        if not line.strip():
            continue
        parts = line.rstrip("\n").split("\t")
        if len(parts) < len(header):
            parts.extend([""] * (len(header) - len(parts)))
        rows.append(dict(zip(header, parts[:len(header)])))
    return pd.DataFrame(rows)


def parse_ma_counts(match_json_path):
    """Extract candidate diplotype counts per target gene from -matcher -ma JSON."""
    with open(match_json_path, "r") as f:
        data = json.load(f)

    counts = {}
    gene_entries = data.get("results", data.get("genes", []))
    if isinstance(gene_entries, dict):
        gene_entries = list(gene_entries.values())

    for entry in gene_entries:
        gene = entry.get("gene", "")
        if gene in TARGET_GENES:
            diplotypes = entry.get("diplotypes", [])
            match_data = entry.get("matchData", {})
            missing_pos = match_data.get("missingPositions", [])
            counts[gene] = {
                "ma_diplotype_count": len(diplotypes),
                "missing_pos_count": len(missing_pos)
            }
    return counts


def collect_mode_results(mode_name, full_dir, ma_dir, sample_meta):
    valid_samples = set(sample_meta["SampleID"])
    tsv_files = sorted(glob.glob(os.path.join(full_dir, "*.report.tsv")))
    ma_files = sorted(glob.glob(os.path.join(ma_dir, "*.match.json")))

    print(f"[INFO] {mode_name}: found {len(tsv_files)} report.tsv files and {len(ma_files)} -ma match.json files.")
    if len(tsv_files) != len(valid_samples):
        sys.exit(f"[ERROR] Expected {len(valid_samples)} report.tsv files for {mode_name}, found {len(tsv_files)}.")

    # Map -ma match.json by sample
    ma_by_sample = {}
    for mf in ma_files:
        sid = extract_sample_id(mf, valid_samples)
        if sid:
            ma_by_sample[sid] = parse_ma_counts(mf)

    records = []
    sample_pop = dict(zip(sample_meta["SampleID"], sample_meta["Population"]))
    sample_super = dict(zip(sample_meta["SampleID"], sample_meta["Superpopulation"]))

    printed_cols = False
    for tf in tsv_files:
        sid = extract_sample_id(tf, valid_samples)
        if not sid:
            continue
        df_t = parse_calls_tsv(tf)
        if df_t.empty:
            continue

        if not printed_cols:
            print(f"[INFO] {mode_name} report.tsv columns: {df_t.columns.tolist()}")
            printed_cols = True

        # Case-insensitive column lookup
        col_lookup = {c.lower(): c for c in df_t.columns}
        c_gene = col_lookup.get("gene", "Gene")
        c_dip = col_lookup.get("source diplotype", col_lookup.get("diplotype", ""))
        c_pheno = col_lookup.get("phenotype", "")
        c_as = col_lookup.get("activity score", "")
        c_miss = col_lookup.get("missing positions", "")
        c_uncall = col_lookup.get("uncallable haplotypes", "")

        seen_genes = set()
        for _, row in df_t.iterrows():
            gene = str(row.get(c_gene, "")).strip()
            if gene not in TARGET_GENES:
                continue
            seen_genes.add(gene)

            dip = str(row.get(c_dip, "")).strip() if c_dip else ""
            pheno = str(row.get(c_pheno, "")).strip() if c_pheno else ""
            act_score = str(row.get(c_as, "")).strip() if c_as else ""
            miss_str = str(row.get(c_miss, "")).strip() if c_miss else ""
            uncall_str = str(row.get(c_uncall, "")).strip() if c_uncall else ""

            # Classify call status
            is_uncalled = (dip == "" or dip.lower() in ["not called", "no call", "nan", "none"])
            # Multi-diplotype ambiguity (PharmCAT separates tied calls with " OR " or ";")
            n_top_diplotypes = 0 if is_uncalled else len([d for d in dip.replace(" OR ", ";").split(";") if d.strip()])
            is_ambiguous = (n_top_diplotypes > 1)
            is_slco1b1_fallback = (gene == "SLCO1B1" and "rs4149056" in dip.lower())

            ma_info = ma_by_sample.get(sid, {}).get(gene, {})
            records.append({
                "Mode": mode_name,
                "SampleID": sid,
                "Superpopulation": sample_super[sid],
                "Population": sample_pop[sid],
                "Gene": gene,
                "Source_Diplotype": dip if not is_uncalled else "NOT_CALLED",
                "Phenotype": pheno if pheno else "NOT_CALLED",
                "Activity_Score": act_score,
                "Top_Diplotype_Count": n_top_diplotypes,
                "MA_Diplotype_Count": ma_info.get("ma_diplotype_count", -1),
                "Is_Uncalled": is_uncalled,
                "Is_Top_Ambiguous": is_ambiguous,
                "SLCO1B1_rs4149056_Fallback": is_slco1b1_fallback,
                "Missing_Positions": miss_str,
                "Uncallable_Haplotypes": uncall_str
            })

        # Ensure every target gene has a row even if omitted from TSV
        for g in TARGET_GENES:
            if g not in seen_genes:
                ma_info = ma_by_sample.get(sid, {}).get(g, {})
                records.append({
                    "Mode": mode_name,
                    "SampleID": sid,
                    "Superpopulation": sample_super[sid],
                    "Population": sample_pop[sid],
                    "Gene": g,
                    "Source_Diplotype": "NOT_CALLED",
                    "Phenotype": "NOT_CALLED",
                    "Activity_Score": "",
                    "Top_Diplotype_Count": 0,
                    "MA_Diplotype_Count": ma_info.get("ma_diplotype_count", -1),
                    "Is_Uncalled": True,
                    "Is_Top_Ambiguous": False,
                    "SLCO1B1_rs4149056_Fallback": False,
                    "Missing_Positions": "",
                    "Uncallable_Haplotypes": ""
                })

    return pd.DataFrame(records)


def main():
    with open("config/ext_compression.yaml", "r") as f:
        cfg = yaml.safe_load(f)

    pharmcat_jar = cfg["paths"]["pharmcat_jar"]
    proc_dir = "data/processed/extension"
    qc_dir = "results/extension/qc"
    os.makedirs(qc_dir, exist_ok=True)

    # Load target sample metadata (992 samples)
    panel = pd.read_csv("data/raw/extension/integrated_call_samples.panel", sep=r"\s+", engine="python")
    panel = panel.rename(columns={"sample": "SampleID", "pop": "Population", "super_pop": "Superpopulation"})
    target_ids = pd.read_csv(f"{proc_dir}/samples_all_target.txt", header=None, names=["SampleID"])
    sample_meta = target_ids.merge(panel[["SampleID", "Population", "Superpopulation"]], on="SampleID", how="left")
    assert len(sample_meta) == 992, f"Expected 992 target samples, got {len(sample_meta)}"

    genes_arg = ",".join(TARGET_GENES)

    modes = {
        "Mode1_Strict": f"{proc_dir}/full_mode1_strict.vcf.bgz",
        "Mode2_MaskRef": f"{proc_dir}/full_mode2_maskref.vcf.bgz"
    }

    mode_dfs = {}
    for mode_name, vcf_path in modes.items():
        if not os.path.exists(vcf_path):
            sys.exit(f"[ERROR] Missing input VCF: {vcf_path}")

        full_out = f"{proc_dir}/pharmcat_full/{mode_name}/full"
        ma_out = f"{proc_dir}/pharmcat_full/{mode_name}/matcher_ma"
        os.makedirs(full_out, exist_ok=True)
        os.makedirs(ma_out, exist_ok=True)

        # 1. Standard PharmCAT run (Matcher + Phenotyper + Reporter, CPIC JSON + Calls-Only TSV)
        existing_tsvs = glob.glob(os.path.join(full_out, "*.report.tsv"))
        if len(existing_tsvs) < 992:
            cmd_full = (
                f"java -Xmx4g -jar {pharmcat_jar} "
                f"-vcf {vcf_path} -g {genes_arg} -rs CPIC "
                f"-reporterJson -reporterCallsOnlyTsv "
                f"-bf {mode_name} -o {full_out}"
            )
            run_cmd(cmd_full, f"PharmCAT full pipeline ({mode_name})")
        else:
            print(f"[INFO] {mode_name} full PharmCAT outputs already present ({len(existing_tsvs)} TSVs).")

        # 2. Separate Matcher-only -ma pass to audit full candidate multiplicity
        existing_ma = glob.glob(os.path.join(ma_out, "*.match.json"))
        if len(existing_ma) < 992:
            cmd_ma = (
                f"java -Xmx4g -jar {pharmcat_jar} "
                f"-matcher -ma -vcf {vcf_path} -g {genes_arg} "
                f"-bf {mode_name}_ma -o {ma_out}"
            )
            run_cmd(cmd_ma, f"PharmCAT Matcher -ma audit ({mode_name})")
        else:
            print(f"[INFO] {mode_name} -ma match.json outputs already present ({len(existing_ma)} files).")

        df_mode = collect_mode_results(mode_name, full_out, ma_out, sample_meta)
        out_calls = f"{qc_dir}/pharmcat_calls_{mode_name.lower()}.tsv"
        df_mode.to_csv(out_calls, sep="\t", index=False)
        mode_dfs[mode_name] = df_mode
        print(f"[SUCCESS] Saved {len(df_mode)} rows to {out_calls}")

    # ------------------------------------------------------------------
    # 3. Callability & Ambiguity Audit by Mode x Superpopulation x Gene
    # ------------------------------------------------------------------
    all_calls = pd.concat(mode_dfs.values(), ignore_index=True)
    call_rows = []
    for (mode, sp, gene), grp in all_calls.groupby(["Mode", "Superpopulation", "Gene"]):
        n = len(grp)
        n_called = int((~grp["Is_Uncalled"]).sum())
        n_unambig = int(((~grp["Is_Uncalled"]) & (~grp["Is_Top_Ambiguous"])).sum())
        n_ambig = int(grp["Is_Top_Ambiguous"].sum())
        n_fallback = int(grp["SLCO1B1_rs4149056_Fallback"].sum())
        n_ma_multi = int((grp["MA_Diplotype_Count"] > 1).sum())
        call_rows.append({
            "Mode": mode,
            "Superpopulation": sp,
            "Gene": gene,
            "N_Total": n,
            "N_Called": n_called,
            "N_Unambiguous_Top": n_unambig,
            "N_Ambiguous_Top": n_ambig,
            "N_Uncalled": n - n_called,
            "SLCO1B1_rs4149056_Fallback": n_fallback,
            "N_MA_MultiCandidate": n_ma_multi,
            "Pct_Unambiguous": round(100.0 * n_unambig / n, 2)
        })

    df_callability = pd.DataFrame(call_rows)
    call_tsv = f"{qc_dir}/pharmcat_callability_audit.tsv"
    df_callability.to_csv(call_tsv, sep="\t", index=False)

    # ------------------------------------------------------------------
    # 4. Mode 1 vs. Mode 2 Exact Sample-Level Concordance Audit
    # ------------------------------------------------------------------
    m1 = mode_dfs["Mode1_Strict"].rename(columns={
        "Source_Diplotype": "M1_Diplotype", "Phenotype": "M1_Phenotype",
        "MA_Diplotype_Count": "M1_MA_Count"
    })
    m2 = mode_dfs["Mode2_MaskRef"].rename(columns={
        "Source_Diplotype": "M2_Diplotype", "Phenotype": "M2_Phenotype",
        "MA_Diplotype_Count": "M2_MA_Count"
    })
    merged = m1[["SampleID", "Superpopulation", "Population", "Gene", "M1_Diplotype", "M1_Phenotype", "M1_MA_Count"]].merge(
        m2[["SampleID", "Gene", "M2_Diplotype", "M2_Phenotype", "M2_MA_Count"]],
        on=["SampleID", "Gene"], how="inner"
    )
    merged["Diplotype_Match"] = merged["M1_Diplotype"] == merged["M2_Diplotype"]
    merged["Phenotype_Match"] = merged["M1_Phenotype"] == merged["M2_Phenotype"]

    conc_rows = []
    for (sp, gene), grp in merged.groupby(["Superpopulation", "Gene"]):
        n = len(grp)
        d_match = int(grp["Diplotype_Match"].sum())
        p_match = int(grp["Phenotype_Match"].sum())
        conc_rows.append({
            "Superpopulation": sp,
            "Gene": gene,
            "N_Samples": n,
            "Diplotype_Exact_Match": d_match,
            "Diplotype_Discordant": n - d_match,
            "Diplotype_Concordance_Pct": round(100.0 * d_match / n, 2),
            "Phenotype_Exact_Match": p_match,
            "Phenotype_Discordant": n - p_match,
            "Phenotype_Concordance_Pct": round(100.0 * p_match / n, 2),
            "Mean_M1_MA_Candidates": round(grp["M1_MA_Count"].mean(), 2),
            "Mean_M2_MA_Candidates": round(grp["M2_MA_Count"].mean(), 2)
        })

    df_conc = pd.DataFrame(conc_rows)
    conc_tsv = f"{qc_dir}/mode1_vs_mode2_concordance.tsv"
    df_conc.to_csv(conc_tsv, sep="\t", index=False)

    # Save any sample-level discordances between Mode 1 and Mode 2
    diffs = merged[(~merged["Diplotype_Match"]) | (~merged["Phenotype_Match"])]
    diff_tsv = f"{qc_dir}/mode1_vs_mode2_discordances.tsv"
    diffs.to_csv(diff_tsv, sep="\t", index=False)

    print("\n================ CALLABILITY AUDIT ================")
    print(df_callability.to_string(index=False))
    print("\n=========== MODE 1 vs MODE 2 CONCORDANCE ==========")
    print(df_conc.to_string(index=False))
    print(f"\n[INFO] Total Mode 1 vs. Mode 2 sample-gene discordances: {len(diffs)} (saved to {diff_tsv})")


if __name__ == "__main__":
    main()
