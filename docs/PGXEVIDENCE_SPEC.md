# PGxEvidence v0.1 — Evidence-Provenance Auditor for Cardiovascular Pharmacogenomics

> **Central Idea:** A pharmacogenomic recommendation is only as interpretable as the genetic evidence supporting it. `PGxEvidence` makes that evidence visible, traceable, and auditable — from individual genomic positions to cardiovascular medication guidelines.

## Scope & Boundaries
- **Role:** Audit-only research software prototype that validates genomic inputs, records site-level provenance and resource-mask annotations without silently altering genotypes, imports outputs from existing callers (`PharmCAT v3.4.0`), and traces downstream interpretations backward to site-level evidence.
- **Not a competing caller or clinical tool:** `PGxEvidence` does not replace PharmCAT/PyPGx and is **not** a clinical decision-support system. Benchmark demonstrations use non-clinical 1000 Genomes GRCh38 reference samples (five unpooled South Asian groups + European comparator) and do not estimate clinical adverse events, patient outcomes, or assay cost savings.
- **Initial Cardiovascular Focus:** `CYP2C19` (clopidogrel; preserving ACS/PCI, non-ACS/PCI cardiovascular, and neurovascular contexts), `SLCO1B1` (atorvastatin & rosuvastatin), and `ABCG2` (rosuvastatin, with explicit `no_recommendation` state for atorvastatin under 2022 CPIC guidelines).

## Three-Level Normalised Data Model
1. **Level 1 (`site_evidence.tsv`):** Per `sample × position` record distinguishing `observed_reference_genotype`, `observed_reference_low_qual`, `observed_variant_genotype`, `explicit_no_call`, `absent_in_vcf`, `filtered_record`, and (only via explicit simulation) `reference_assumed`, alongside separate `resource_mask_accessible` annotations.
2. **Level 2 (`gene_interpretation.tsv`):** Per `sample × gene × caller × policy` record linking imported diplotypes/phenotypes to site-level completeness, phase provenance, and ambiguity reasons.
3. **Level 3 (`guideline_interpretation.tsv`):** Per `sample × drug × scenario × clinical_context` record enforcing six controlled guideline-scope states (`not_in_scope`, `not_applicable`, `context_missing`, `not_evaluable`, `no_recommendation`, `recommendation_resolved`) with a backward provenance trace string.

## Installation & Quickstart
```bash
conda activate cvd-pgx-ext
pip install -e . --no-build-isolation --no-deps
pytest -v
```

### Default Audit-Only Workflow
```bash
pgxevidence audit \
  --vcf data/processed/extension/full_mode1_strict.vcf.bgz \
  --fasta tools/pharmcat-3.4.0/reference.fna.bgz \
  --required-sites audit_ledger/required_sites_grch38.tsv \
  --genes CYP2C19,SLCO1B1,ABCG2 \
  --mask data/raw/extension/20160622.allChr.mask.bed \
  --output results/pgxevidence_v01/mode1_audit

pgxevidence trace \
  --audit results/pgxevidence_v01/mode1_audit \
  --pharmcat-tsv results/extension/qc/pharmcat_calls_mode1_strict.tsv \
  --clopidogrel-context ACS_PCI \
  --output results/pgxevidence_v01/mode1_trace
```

### Explicit Non-Default Provisional Scenario
```bash
pgxevidence simulate-reference-assignment \
  --audit results/pgxevidence_v01/mode1_audit \
  --output results/pgxevidence_v01/mode2_simulated
```

## Verification Suite
`tests/test_pgxevidence.py` verifies adversarial synthetic fixtures covering: absent VCF rows inside/outside masks, explicit `./.` no-calls, clean vs. low-quality `0/0` genotypes, unphased heterozygotes, multi-candidate diplotype ambiguity, `ABCG2`+atorvastatin `no_recommendation`, missing clopidogrel context (`context_missing`), out-of-scope genes (`not_in_scope`), and hard halting on FASTA REF base mismatches.
