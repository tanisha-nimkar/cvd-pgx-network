"""Imports PharmCAT outputs and traces them backward to Level-1 site evidence (3-level schema)."""
from __future__ import annotations
from pathlib import Path
import pandas as pd

from .provenance_model import CLOPIDOGREL_CONTEXTS, IMPLEMENTED_GENES, write_manifest


def _evaluate_guideline_scope(
    gene: str, drug: str, phenotype: str, is_uncalled: bool, is_ambiguous: bool,
    clinical_context: str | None
) -> tuple[str, str]:
    """Returns (guideline_scope_status, final_resolution_state) using strict 6-state vocabulary."""
    if gene not in IMPLEMENTED_GENES or drug not in {"clopidogrel", "atorvastatin", "rosuvastatin"}:
        return "not_in_scope", "not_applicable"

    # Explicit irrelevant gene-drug pairings (excluded from endpoint denominators)
    if (gene == "CYP2C19" and drug in {"atorvastatin", "rosuvastatin"}) or (
        gene in {"SLCO1B1", "ABCG2"} and drug == "clopidogrel"
    ):
        return "not_applicable", "not_applicable"

    # Explicit 2022 CPIC guideline outcome: ABCG2 has insufficient evidence / no recommendation for atorvastatin
    if gene == "ABCG2" and drug == "atorvastatin":
        return "no_recommendation", "resolved"

    # Clopidogrel requires explicit clinical indication context
    if gene == "CYP2C19" and drug == "clopidogrel":
        if not clinical_context or clinical_context not in CLOPIDOGREL_CONTEXTS:
            return "context_missing", "unresolved"

    if is_uncalled or not phenotype or str(phenotype).strip() in ("", "nan", "Indeterminate", "No Result"):
        return "not_evaluable", "unresolved"
    if is_ambiguous and "/" in str(phenotype):
        return "not_evaluable", "unresolved"

    return "recommendation_resolved", "resolved"


def run_pharmcat_trace(
    audit_dir: Path,
    pharmcat_tsv: Path,
    output_dir: Path,
    caller_version: str = "PharmCAT-3.4.0",
    allele_def_release: str = "PharmCAT-3.4.0-bundled",
    clopidogrel_context: str | None = "ACS_PCI",
    extra_drug_queries: list[tuple[str, str, str]] | None = None,
) -> tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    site_df = pd.read_csv(audit_dir / "site_evidence.tsv", sep="\t")
    pcat_df = pd.read_csv(pharmcat_tsv, sep="\t")
    policy_id = str(site_df["policy_id"].iloc[0]) if len(site_df) else "unknown"

    # Build Level-2: Sample x Gene Interpretation linked to Level-1 site counts
    grouped = site_df.groupby(["sample_id", "gene"])
    gene_rows = []
    for _, r in pcat_df.iterrows():
        sid, gene = str(r["SampleID"]), str(r["Gene"])
        sub = grouped.get_group((sid, gene)) if (sid, gene) in grouped.groups else pd.DataFrame()
        n_tot = len(sub)
        n_obs = int(sub["evidence_state"].isin(["observed_reference_genotype", "observed_variant_genotype"]).sum()) if n_tot else 0
        n_abs = int((sub["evidence_state"] == "absent_in_vcf").sum()) if n_tot else 0
        n_noc = int((sub["evidence_state"] == "explicit_no_call").sum()) if n_tot else 0
        n_ass = int((sub["evidence_state"] == "reference_assumed").sum()) if n_tot else 0
        n_low = int(sub["evidence_state"].isin(["observed_reference_low_qual", "filtered_record"]).sum()) if n_tot else 0

        phases = set(sub["phase_state"].dropna()) if n_tot else set()
        if "unphased" in phases:
            phase_source, linked = "unphased", "false"
        elif "source_phased" in phases and n_abs == 0 and n_noc == 0:
            phase_source, linked = "source_phased", "true"
        elif "source_phased" in phases:
            phase_source, linked = "source_phased_partial", "partial"
        else:
            phase_source, linked = "unknown", "unknown"

        is_unc = bool(r.get("Is_Uncalled", False))
        is_amb = bool(r.get("Is_Top_Ambiguous", False))
        pheno_str = str(r.get("Phenotype", "")).strip()
        if is_unc and (n_abs + n_noc) == 0:
            amb_reason = "unassigned_or_uncallable_allele_complete_sites"
        elif is_unc:
            amb_reason = "incomplete_site_evidence_or_uncallable"
        elif pheno_str in ("Indeterminate", "No Result", "Unknown"):
            amb_reason = "indeterminate_phenotype_uncertain_allele_function"
        elif is_amb:
            amb_reason = "multi_candidate_diplotype"
        elif n_ass > 0:
            amb_reason = "resolved_under_provisional_reference_assumption"
        else:
            amb_reason = "none"

        gene_rows.append({
            "sample_id": sid,
            "superpopulation": r.get("Superpopulation", "NA"),
            "population": r.get("Population", "NA"),
            "gene": gene,
            "caller_name": "PharmCAT",
            "caller_version": caller_version,
            "policy_id": policy_id,
            "required_sites_total": n_tot,
            "sites_observed": n_obs,
            "sites_absent": n_abs,
            "sites_explicit_nocall": n_noc,
            "sites_reference_assumed": n_ass,
            "sites_low_qual_or_filtered": n_low,
            "phase_source": phase_source,
            "defining_variants_phase_linked": linked,
            "candidate_diplotypes": r.get("Source_Diplotype", ""),
            "phenotype_possibilities": r.get("Phenotype", ""),
            "is_uncalled": is_unc,
            "is_top_ambiguous": is_amb,
            "ambiguity_reason": amb_reason,
            "allele_definition_release": allele_def_release,
        })

    gene_df = pd.DataFrame(gene_rows)
    gene_path = output_dir / "gene_interpretation.tsv"
    gene_df.to_csv(gene_path, sep="\t", index=False)

    # Build Level-3: Sample x Drug x Context Guideline Interpretation (preserves scope states)
    default_pairs = [
        ("CYP2C19", "clopidogrel", "standard_75mg"),
        ("SLCO1B1", "atorvastatin", "40mg_vs_80mg"),
        ("ABCG2", "atorvastatin", "40mg_vs_80mg"),
        ("SLCO1B1", "rosuvastatin", "20mg_vs_40mg"),
        ("ABCG2", "rosuvastatin", "20mg_vs_40mg"),
    ]
    if extra_drug_queries:
        default_pairs.extend(extra_drug_queries)

    guide_rows = []
    for _, gr in gene_df.iterrows():
        for g_target, drug, scenario in default_pairs:
            if gr["gene"] != g_target:
                continue
            ctx = clopidogrel_context if drug == "clopidogrel" else "statin_intensity_scenario"
            scope_state, final_state = _evaluate_guideline_scope(
                gr["gene"], drug, gr["phenotype_possibilities"],
                bool(gr["is_uncalled"]), bool(gr["is_top_ambiguous"]), ctx
            )
            trace_str = (
                f"policy={policy_id}|obs={gr['sites_observed']}/"
                f"{gr['required_sites_total']}|assumed={gr['sites_reference_assumed']}|"
                f"absent={gr['sites_absent']}|nocall={gr['sites_explicit_nocall']}|"
                f"phase={gr['phase_source']}"
            )
            guide_rows.append({
                "sample_id": gr["sample_id"],
                "gene": gr["gene"],
                "drug": drug,
                "dose_scenario": scenario,
                "clinical_context": ctx if ctx else "MISSING",
                "guideline_version": "CPIC-2022",
                "policy_id": policy_id,
                "imported_phenotype": gr["phenotype_possibilities"],
                "guideline_scope_status": scope_state,
                "final_resolution_state": final_state,
                "backward_provenance_trace": trace_str,
            })

    guide_path = output_dir / "guideline_interpretation.tsv"
    pd.DataFrame(guide_rows).to_csv(guide_path, sep="\t", index=False)

    write_manifest(output_dir / "input_manifest.json", {
        "command": "trace",
        "policy_id": policy_id,
        "audit_dir": str(audit_dir),
        "pharmcat_tsv": str(pharmcat_tsv),
        "caller_version": caller_version,
        "clopidogrel_context": clopidogrel_context,
    })
    return gene_path, guide_path
