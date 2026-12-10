"""Controlled vocabularies, provenance manifest, and 3-level normalised output schemas."""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

# Controlled Level-1 Site Evidence States (never silently conflate absent vs assumed vs observed)
SITE_EVIDENCE_STATES = frozenset({
    "observed_reference_genotype",
    "observed_reference_low_qual",
    "observed_variant_genotype",
    "explicit_no_call",
    "absent_in_vcf",
    "filtered_record",
    "reference_assumed",        # ONLY permitted via explicit simulate-reference-assignment
    "read_supported_reference", # Reserved for optional read-level audit module
})

# Controlled Level-3 Guideline Scope States (separates software scope from CPIC outcomes)
GUIDELINE_SCOPE_STATES = frozenset({
    "not_in_scope",
    "not_applicable",
    "context_missing",
    "not_evaluable",
    "no_recommendation",
    "recommendation_resolved",
})

# Implemented 3-gene 2022 CPIC Cardiovascular Scope
IMPLEMENTED_GENES = frozenset({"CYP2C19", "SLCO1B1", "ABCG2"})
CLOPIDOGREL_CONTEXTS = frozenset({
    "ACS_PCI",
    "other_cardiovascular_non_ACS_PCI",
    "neurovascular",
})

def write_manifest(out_path: Path, payload: dict[str, Any]) -> None:
    manifest = {
        "tool": "PGxEvidence",
        "version": "0.1.0",
        "disclaimer": "Research interpretation auditor only; not a clinical decision-support system.",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        **payload,
    }
    out_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
