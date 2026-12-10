"""Audit-only Level-1 site evidence engine. Never modifies or injects genotypes."""
from __future__ import annotations
from pathlib import Path
import pandas as pd

from .io_validators import (
    FastaValidator,
    inspect_vcf_header,
    is_pos_in_bed,
    load_bed_intervals,
    open_text_maybe_gz,
    sha256_file,
)
from .provenance_model import write_manifest


def _classify_sample_gt(
    gt: str, filt: str, dp: str, gq: str, min_dp: int = 10, min_gq: int = 20
) -> tuple[str, str]:
    """Returns (evidence_state, phase_state) strictly preserving observed vs no-call vs low-qual."""
    if "|" in gt:
        phase = "source_phased"
        alleles = gt.split("|")
    elif "/" in gt:
        phase = "unphased"
        alleles = gt.split("/")
    else:
        phase = "missing"
        alleles = [gt]

    if any(a == "." or a == "" for a in alleles):
        return "explicit_no_call", "missing"

    if filt not in ("PASS", "."):
        return "filtered_record", phase

    is_hom_ref = all(a == "0" for a in alleles)
    low_qual = False
    if dp not in ("", ".") and int(dp) < min_dp:
        low_qual = True
    if gq not in ("", ".") and int(gq) < min_gq:
        low_qual = True

    if is_hom_ref:
        return ("observed_reference_low_qual" if low_qual else "observed_reference_genotype"), phase
    return "observed_variant_genotype", phase


def run_site_audit(
    vcf_path: Path,
    fasta_path: Path,
    required_sites_path: Path,
    output_dir: Path,
    genes: list[str] | None = None,
    mask_bed_path: Path | None = None,
    min_dp: int = 10,
    min_gq: int = 20,
) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    req_df = pd.read_csv(required_sites_path, sep="\t")
    if genes:
        req_df = req_df[req_df["Gene"].isin(genes)].copy()

    fasta = FastaValidator(fasta_path)
    bed_intervals = load_bed_intervals(mask_bed_path)
    vcf_meta = inspect_vcf_header(vcf_path)
    samples = vcf_meta["samples"]

    # 1. Validate FASTA REF concordance & exact 0-based BED mask annotation for every required site
    coord_rows = []
    target_lookup: dict[tuple[str, int], dict] = {}
    for _, r in req_df.iterrows():
        chrom, pos, ref, alt, gene = str(r["Chrom"]), int(r["Position"]), str(r["Ref"]), str(r["Alt"]), str(r["Gene"])
        fasta.assert_ref_matches(chrom, pos, ref)
        in_mask = is_pos_in_bed(chrom, pos, bed_intervals) if mask_bed_path else False
        info = {
            "gene": gene, "chrom": chrom, "pos_1based": pos,
            "bed_start_0based": pos - 1, "bed_end_1based": pos,
            "ref": ref, "alt": alt, "fasta_ref_match": True,
            "resource_mask_accessible": in_mask,
        }
        coord_rows.append(info)
        target_lookup[(chrom, pos)] = info

    coord_df = pd.DataFrame(coord_rows)
    coord_df.to_csv(output_dir / "coordinate_audit.tsv", sep="\t", index=False)

    # 2. Stream VCF and capture records at required coordinates only
    observed_records: dict[tuple[str, int], dict] = {}
    with open_text_maybe_gz(vcf_path) as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            chrom, pos = parts[0], int(parts[1])
            if (chrom, pos) not in target_lookup:
                continue
            ref, alt, filt, fmt = parts[3], parts[4], parts[6], parts[8]
            fasta.assert_ref_matches(chrom, pos, ref)
            observed_records[(chrom, pos)] = {
                "ref": ref, "alt": alt, "filter": filt,
                "fmt_keys": fmt.split(":"), "sample_vals": parts[9:],
            }

    # 3. Emit Level-1 Site Evidence table (audit-only: absent stays absent_in_vcf)
    ev_rows = []
    for (chrom, pos), info in target_lookup.items():
        rec = observed_records.get((chrom, pos))
        if rec is None:
            for sid in samples:
                ev_rows.append({
                    "sample_id": sid, "gene": info["gene"], "chrom": chrom, "pos": pos,
                    "ref": info["ref"], "alt": info["alt"], "vcf_type": vcf_meta["vcf_type"],
                    "record_presence": "absent_in_vcf", "filter_status": "NA",
                    "source_gt": "NA", "gt_dp": "NA", "gt_gq": "NA",
                    "evidence_state": "absent_in_vcf", "phase_state": "missing",
                    "resource_mask_accessible": info["resource_mask_accessible"],
                    "fasta_ref_match": True, "policy_id": "audit-only",
                })
        else:
            keys = rec["fmt_keys"]
            idx_gt = keys.index("GT") if "GT" in keys else 0
            idx_dp = keys.index("DP") if "DP" in keys else -1
            idx_gq = keys.index("GQ") if "GQ" in keys else -1
            for sid, raw_val in zip(samples, rec["sample_vals"]):
                vals = raw_val.split(":")
                gt = vals[idx_gt] if idx_gt < len(vals) else "."
                dp = vals[idx_dp] if (idx_dp != -1 and idx_dp < len(vals)) else "."
                gq = vals[idx_gq] if (idx_gq != -1 and idx_gq < len(vals)) else "."
                ev_state, ph_state = _classify_sample_gt(gt, rec["filter"], dp, gq, min_dp, min_gq)
                ev_rows.append({
                    "sample_id": sid, "gene": info["gene"], "chrom": chrom, "pos": pos,
                    "ref": rec["ref"], "alt": rec["alt"], "vcf_type": vcf_meta["vcf_type"],
                    "record_presence": "present", "filter_status": rec["filter"],
                    "source_gt": gt, "gt_dp": dp, "gt_gq": gq,
                    "evidence_state": ev_state, "phase_state": ph_state,
                    "resource_mask_accessible": info["resource_mask_accessible"],
                    "fasta_ref_match": True, "policy_id": "audit-only",
                })

    ev_path = output_dir / "site_evidence.tsv"
    pd.DataFrame(ev_rows).to_csv(ev_path, sep="\t", index=False)

    write_manifest(output_dir / "input_manifest.json", {
        "command": "audit",
        "policy_id": "audit-only",
        "vcf_path": str(vcf_path),
        "vcf_sha256": sha256_file(vcf_path),
        "vcf_meta": {k: v for k, v in vcf_meta.items() if k != "samples"},
        "fasta_path": str(fasta_path),
        "fasta_sha256": sha256_file(fasta_path) if fasta_path.stat().st_size < 50_000_000 else "deferred_large_fasta_use_fai",
        "required_sites_path": str(required_sites_path),
        "required_sites_sha256": sha256_file(required_sites_path),
        "mask_bed_path": str(mask_bed_path) if mask_bed_path else None,
        "mask_bed_sha256": sha256_file(mask_bed_path) if mask_bed_path else None,
    })
    return ev_path
