"""Explicit scenario simulation: provisional resource-mask reference assignment (NEVER default)."""
from __future__ import annotations
from pathlib import Path
import pandas as pd
from .provenance_model import write_manifest


def simulate_provisional_mask(audit_dir: Path, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    ev_df = pd.read_csv(audit_dir / "site_evidence.tsv", sep="\t")

    # ONLY absent_in_vcf sites inside resource_mask_accessible become reference_assumed.
    # explicit_no_call and mask-inaccessible sites are NEVER altered.
    mask_eligible = (ev_df["evidence_state"] == "absent_in_vcf") & (ev_df["resource_mask_accessible"] == True)
    sim_df = ev_df.copy()
    sim_df.loc[mask_eligible, "evidence_state"] = "reference_assumed"
    sim_df["policy_id"] = "resource-mask-provisional"

    out_path = output_dir / "site_evidence.tsv"
    sim_df.to_csv(out_path, sep="\t", index=False)

    write_manifest(output_dir / "input_manifest.json", {
        "command": "simulate-reference-assignment",
        "policy_id": "resource-mask-provisional",
        "warning": (
            "PROVISIONAL SCENARIO ONLY: reference_assumed reflects a resource-level mask assumption, "
            "NOT verified sample-level genotype coverage or read support."
        ),
        "source_audit_dir": str(audit_dir),
        "sites_marked_reference_assumed": int(mask_eligible.sum()),
    })
    return out_path
