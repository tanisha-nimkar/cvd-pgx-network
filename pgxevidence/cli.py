"""Command-line interface for PGxEvidence v0.1 (audit-only default)."""
from __future__ import annotations
import argparse
from pathlib import Path
from .site_auditor import run_site_audit
from .simulator import simulate_provisional_mask
from .pharmcat_importer import run_pharmcat_trace


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="pgxevidence",
        description="PGxEvidence v0.1 — Audit-only evidence-provenance framework for PGx interpretation.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_aud = sub.add_parser("audit", help="Audit-only VCF/FASTA/mask site evidence (never alters genotypes).")
    p_aud.add_argument("--vcf", type=Path, required=True)
    p_aud.add_argument("--fasta", type=Path, required=True)
    p_aud.add_argument("--required-sites", type=Path, required=True)
    p_aud.add_argument("--genes", type=str, default="CYP2C19,SLCO1B1,ABCG2")
    p_aud.add_argument("--mask", type=Path, default=None)
    p_aud.add_argument("--output", type=Path, required=True)

    p_sim = sub.add_parser(
        "simulate-reference-assignment",
        help="Explicitly simulate provisional resource-mask reference assignment (non-default scenario).",
    )
    p_sim.add_argument("--audit", type=Path, required=True)
    p_sim.add_argument("--output", type=Path, required=True)

    p_tr = sub.add_parser("trace", help="Import PharmCAT TSV and trace backward to Level-1 site evidence.")
    p_tr.add_argument("--audit", type=Path, required=True)
    p_tr.add_argument("--pharmcat-tsv", type=Path, required=True)
    p_tr.add_argument("--clopidogrel-context", type=str, default="ACS_PCI")
    p_tr.add_argument("--output", type=Path, required=True)

    args = parser.parse_args()
    if args.cmd == "audit":
        out = run_site_audit(
            vcf_path=args.vcf, fasta_path=args.fasta, required_sites_path=args.required_sites,
            output_dir=args.output, genes=[g.strip() for g in args.genes.split(",") if g.strip()],
            mask_bed_path=args.mask,
        )
        print(f"[PGxEvidence audit] Wrote Level-1 site evidence to {out}")
    elif args.cmd == "simulate-reference-assignment":
        out = simulate_provisional_mask(audit_dir=args.audit, output_dir=args.output)
        print(f"[PGxEvidence WARNING: PROVISIONAL SCENARIO] Wrote simulated evidence to {out}")
    elif args.cmd == "trace":
        g_out, gd_out = run_pharmcat_trace(
            audit_dir=args.audit, pharmcat_tsv=args.pharmcat_tsv,
            output_dir=args.output, clopidogrel_context=args.clopidogrel_context,
        )
        print(f"[PGxEvidence trace] Wrote {g_out} and {gd_out}")


if __name__ == "__main__":
    main()
