#!/usr/bin/env python3
"""
scripts/ext02_slice_qc_mask.py
Validation Gate V2:
1. Remote-slice chr4 (ABCG2), chr10 (CYP2C19), chr12 (SLCO1B1) for the 992 target samples.
2. Concatenate the 3 loci into a single phased VCF and index.
3. Run pharmcat_vcf_preprocessor with explicit -refFna.
4. Intersect absent core positions (for target genes only) with GRCh38 strict accessibility mask.
5. Generate Mode 1 (Strict No-Call) and Mode 2 (Mask-Verified Reference) VCFs.
"""

import sys
import os
import glob
import subprocess
import yaml
import pandas as pd

def run_cmd(cmd, desc=""):
    if desc:
        print(f"[EXEC] {desc}")
    print(f"       $ {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[ERROR] Command failed with return code {res.returncode}")
        print(f"STDOUT:\n{res.stdout}")
        print(f"STDERR:\n{res.stderr}")
        sys.exit(1)
    return res.stdout

def main():
    with open("config/ext_compression.yaml", "r") as f:
        cfg = yaml.safe_load(f)

    samples_target = "data/processed/extension/samples_all_target.txt"
    base_url = cfg["remote_vcfs"]["base_url"]
    intervals = cfg["genomic_intervals"]
    preprocessor = cfg["paths"]["pharmcat_preprocessor"]
    positions_vcf = cfg["paths"]["pharmcat_positions"]
    strict_mask = cfg["paths"]["strict_mask"]

    slice_dir = "data/raw/extension/slices"
    proc_dir = "data/processed/extension"
    qc_dir = "results/extension/qc"
    os.makedirs(slice_dir, exist_ok=True)
    os.makedirs(proc_dir, exist_ok=True)
    os.makedirs(qc_dir, exist_ok=True)

    # Locate reference FASTA
    ref_fna_candidates = (
        glob.glob("tools/pharmcat-3.4.0/reference.fna*") +
        glob.glob("tools/pharmcat-3.4.0/*.fasta*") +
        glob.glob("tools/pharmcat-3.4.0/*.fna*")
    )
    ref_fna_candidates = [f for f in ref_fna_candidates if not (f.endswith(".fai") or f.endswith(".gzi") or f.endswith(".tar"))]

    if not ref_fna_candidates:
        sys.exit("[ERROR] No reference FASTA found in tools/pharmcat-3.4.0/.")
    ref_fna = ref_fna_candidates[0]
    print(f"[INFO] Using local reference FASTA: {ref_fna}")

    # -------------------------------------------------------------
    # 1. Slices and Concatenation Check
    # -------------------------------------------------------------
    combined_vcf = f"{proc_dir}/target_3genes_phased.vcf.bgz"
    if not os.path.exists(combined_vcf) or os.path.getsize(combined_vcf) == 0:
        sliced_vcfs = []
        gene_to_chr = {"ABCG2": "chr4", "CYP2C19": "chr10", "SLCO1B1": "chr12"}
        for gene, chrom in gene_to_chr.items():
            out_slice = f"{slice_dir}/{gene}_{chrom}_sliced.vcf.gz"
            sliced_vcfs.append(out_slice)
            if not os.path.exists(out_slice) or os.path.getsize(out_slice) == 0:
                remote_url = f"{base_url}/{cfg['remote_vcfs'][chrom]}"
                cmd = (
                    f"bcftools view -S {samples_target} -r {intervals[gene]} {remote_url} "
                    f"-Oz -o {out_slice} && bcftools index -t {out_slice}"
                )
                run_cmd(cmd, f"Remote slicing {gene}")
        run_cmd(
            f"bcftools concat -a {' '.join(sliced_vcfs)} -Oz -o {combined_vcf} && "
            f"bcftools index -t {combined_vcf}",
            "Concatenating gene slices"
        )
    else:
        print(f"[INFO] Combined target VCF already exists: {combined_vcf}")

    # -------------------------------------------------------------
    # 2. Run / Verify Preprocessor Outputs
    # -------------------------------------------------------------
    prep_out_dir = f"{proc_dir}/preprocessor_out"
    os.makedirs(prep_out_dir, exist_ok=True)
    prep_vcf = f"{prep_out_dir}/target_3genes.preprocessed.vcf.bgz"

    if not os.path.exists(prep_vcf) or os.path.getsize(prep_vcf) == 0:
        prep_cmd = (
            f"python {preprocessor} -vcf {combined_vcf} -refFna {ref_fna} "
            f"-o {prep_out_dir} -bf target_3genes"
        )
        run_cmd(prep_cmd, "Running PharmCAT VCF Preprocessor")

    # Index the preprocessed VCF
    run_cmd(f"bcftools index -f -t {prep_vcf}", "Indexing preprocessed VCF")

    # -------------------------------------------------------------
    # 3. Filter Missing Positions Strictly to Target Genes (CYP2C19, SLCO1B1, ABCG2)
    # -------------------------------------------------------------
    missing_vcf = f"{prep_out_dir}/target_3genes.missing_pgx_var.vcf"
    if not os.path.exists(missing_vcf):
        for f_name in os.listdir(prep_out_dir):
            if "missing" in f_name and f_name.endswith(".vcf"):
                missing_vcf = os.path.join(prep_out_dir, f_name)
                break

    print(f"[INFO] Inspecting missing core variants: {missing_vcf}")
    missing_bed = f"{proc_dir}/missing_core_sites_3genes.bed"
    
    cmd_bed = (
        f"bcftools query -f '%CHROM\\t%POS\\t%POS\\t%REF\\t%ALT\\t%INFO/PX\\n' {missing_vcf} "
        f"| awk 'BEGIN {{OFS=\"\\t\"}} ($6 ~ /CYP2C19|SLCO1B1|ABCG2/) {{$2=$2-1; print $0}}' > {missing_bed}"
    )
    run_cmd(cmd_bed, "Filtering missing core sites to target genes")

    # Intersect with strict mask
    intersect_out = f"{proc_dir}/missing_core_strict_mask_intersect_3genes.tsv"
    run_cmd(
        f"bedtools intersect -a {missing_bed} -b {strict_mask} -wa -wb > {intersect_out} || true",
        "Intersecting 3-gene absent sites with GRCh38 strict accessibility mask"
    )

    # Classify absent core sites
    audit_records = []
    mask_verified_positions = []

    if os.path.exists(missing_bed) and os.path.getsize(missing_bed) > 0:
        df_missing = pd.read_csv(missing_bed, sep="\t", header=None,
                                 names=["chrom", "start", "end", "ref", "alt", "gene"])
        
        verified_set = set()
        if os.path.exists(intersect_out) and os.path.getsize(intersect_out) > 0:
            df_int = pd.read_csv(intersect_out, sep="\t", header=None)
            for _, r in df_int.iterrows():
                verified_set.add((str(r[0]), int(r[2])))

        for _, r in df_missing.iterrows():
            chrom = str(r["chrom"])
            pos = int(r["end"])
            gene = str(r["gene"])
            is_masked = (chrom, pos) in verified_set
            audit_records.append({
                "Gene": gene,
                "Chrom": chrom,
                "Position": pos,
                "Ref": r["ref"],
                "Alt": r["alt"],
                "In_GRCh38_Strict_Mask": is_masked,
                "Mode2_Action": "Inject_0/0_Reference" if is_masked else "Retain_NoCall"
            })
            if is_masked:
                mask_verified_positions.append((chrom, pos, r["ref"], r["alt"], gene))

    df_audit = pd.DataFrame(audit_records)
    audit_tsv = f"{qc_dir}/mask_and_missingness_audit.tsv"
    df_audit.to_csv(audit_tsv, sep="\t", index=False)
    print(f"\n[AUDIT] Target 3-gene absent core positions:")
    print(f"        Total absent: {len(df_audit)}")
    if len(df_audit) > 0:
        n_masked = df_audit["In_GRCh38_Strict_Mask"].sum()
        print(f"        Inside strict mask (monomorphic reference): {n_masked}")
        print(f"        Outside strict mask (retained as no-call): {len(df_audit) - n_masked}")

    # -------------------------------------------------------------
    # 4. Build Mode 1 (Strict No-Call) & Mode 2 (Mask-Verified Reference)
    # -------------------------------------------------------------
    mode1_vcf = f"{proc_dir}/full_mode1_strict.vcf.bgz"
    mode2_vcf = f"{proc_dir}/full_mode2_maskref.vcf.bgz"

    run_cmd(f"cp {prep_vcf} {mode1_vcf} && bcftools index -f -t {mode1_vcf}", "Building Mode 1 VCF")

    if len(mask_verified_positions) > 0:
        print(f"[INFO] Injecting {len(mask_verified_positions)} mask-verified reference sites across 992 samples...")
        
        # Clone header directly from prep_vcf
        header_text = run_cmd(f"bcftools view -h {prep_vcf}")
        
        injected_vcf_uncomp = f"{proc_dir}/injected_ref_sites.vcf"
        with open(injected_vcf_uncomp, "w") as f_out:
            # Ensure INFO/PX is defined in header to prevent warnings
            lines = header_text.splitlines()
            for line in lines:
                if line.startswith("#CHROM"):
                    f_out.write('##INFO=<ID=PX,Number=.,Type=String,Description="PharmCAT gene annotation">\n')
                    f_out.write(line + "\n")
                    break
                f_out.write(line + "\n")

            samples_line = [l for l in lines if l.startswith("#CHROM")][0]
            sample_count = len(samples_line.split("\t")) - 9
            genotype_str = "\t".join(["0|0"] * sample_count)
            
            for chrom, pos, ref, alt, gene in mask_verified_positions:
                f_out.write(f"{chrom}\t{pos}\t.\t{ref}\t{alt}\t100\tPASS\tPX={gene}\tGT\t{genotype_str}\n")

        # bgzip produces .vcf.gz
        injected_vcf_gz = f"{proc_dir}/injected_ref_sites.vcf.gz"
        run_cmd(
            f"bgzip -f {injected_vcf_uncomp} && bcftools index -f -t {injected_vcf_gz}",
            "Compressing and indexing reference injection VCF"
        )

        # Concatenate and sort
        run_cmd(
            f"bcftools concat -a {prep_vcf} {injected_vcf_gz} | bcftools sort -Oz -o {mode2_vcf} && "
            f"bcftools index -f -t {mode2_vcf}",
            "Building Mode 2 VCF (sorted concatenation with injected 0|0 sites)"
        )
    else:
        run_cmd(f"cp {mode1_vcf} {mode2_vcf} && bcftools index -f -t {mode2_vcf}", "Building Mode 2 VCF")

    print(f"\n[SUCCESS] Gate V2 Passed:")
    print(f"          Mode 1: {mode1_vcf}")
    print(f"          Mode 2: {mode2_vcf}")

if __name__ == "__main__":
    main()
