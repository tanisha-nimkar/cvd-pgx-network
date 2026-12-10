# Cardiovascular Pharmacogenomics Prioritization Network (cvd-pgx-network)

An end-to-end computational biology workflow for population-stratified variant prioritization across a 6-gene cardiovascular pharmacogenomics panel (CYP2C19, CYP2C9, VKORC1, CYP4F2, SLCO1B1, ABCG2).

## Pipeline Execution
```bash
# Activate environment
conda activate cvd-pgx

# Reproduce entire pipeline
snakemake --cores 1
```

## Key Publication Figures
- Fig 2: South Asian vs. NFE allele frequency comparison (`figures/fig2_freq_comparison.png`)
- Fig 3 & 4: STRING v12.5 first-degree interactome network (`figures/fig4_cytoscape_network.png`)
- Fig 5: Network proximity null distributions (`figures/fig5_proximity.png`)
- Fig 6: Top 30 prioritized variants stacked scores (`figures/fig6_ranking.png`)
- Fig 7: Sensitivity analysis across 593 scenarios (`figures/fig7_sensitivity.png`)

## Status & Governance
- Workflow: Snakemake 9.22.0 (20 rules, fully deterministic)
- Verification: Clean-clone replication passed (100% top-10 candidate variant recovery)
- Git Tag: week12-frozen
- License: MIT Open Academic License

---

## PGxEvidence v0.1 — Audit-Only Evidence-Provenance Extension

> **Core Principle:** A pharmacogenomic recommendation is only as interpretable as the genetic evidence supporting it. `PGxEvidence` makes that evidence visible, traceable, and auditable — from individual genomic positions to cardiovascular medication guidelines.

- **Scope:** Audit-only research software prototype for `CYP2C19` (clopidogrel), `SLCO1B1` (atorvastatin, rosuvastatin), and `ABCG2` (rosuvastatin; explicit `no_recommendation` for atorvastatin) under 2022 CPIC guidelines on GRCh38.
- **Frozen Round 1 Baseline Tag:** `v1.0-round1-baseline`
- **Active Extension Branch:** `extension/pgx-evidence`
- **Technical Specification:** [`docs/PGXEVIDENCE_SPEC.md`](docs/PGXEVIDENCE_SPEC.md)
- **Verified Numbers & Reconciled Denominators:** [`audit_ledger/CANONICAL_LEDGER.md`](audit_ledger/CANONICAL_LEDGER.md)

### Quickstart
```bash
conda activate cvd-pgx-ext
pip install -e . --no-build-isolation --no-deps
pytest -v
pgxevidence --help
```
