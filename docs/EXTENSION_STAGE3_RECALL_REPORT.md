# Extension Stage 3 Closeout Report: Panel Re-Calling, Failure Taxonomy & Phase-Loss Audit
**Date:** 2026-11-26  
**Branch:** `extension/pgx-compression`  
**Software:** PharmCAT v3.4.0, Python 3.11, bcftools 1.25, pandas 3.1.1  

---

## 1. Objectives & Overview
Stage 3 evaluated the compressed marker panels through the official Java PharmCAT v3.4.0 pipeline across 992 unrelated individuals under two distinct assay paradigms:
1. **Protocol 1 (Targeted-Assay Simulation):** Unselected core coordinates default to `0|0` wild-type reference.
2. **Protocol 2 (Strict Missingness Audit):** Unselected core coordinates remain uncalled/missing (`./.`).
Additionally, a whole-cohort Phase-Loss Stress Test (`|` -> `/`) evaluated the clinical consequence of losing statistical phase.

---

## 2. Panel Concordance & Compression Efficiency
- **Full Cohort Size:** 992 samples (SAS = 489, EUR = 503; 2,976 sample-gene tests).
- **Frontier k=4 Equivalence:**
  - `Frontier_k4` (4 SNVs: CYP2C19 *2, *3; SLCO1B1 *5; ABCG2 Q141K) matches the performance of `Baseline_AMP_Tier1_plus_Statin_Proxies` (5 SNVs):
    - Phenotype Concordance (Protocol 1): **71.30% (SAS)**, **78.13% (EUR)**.
    - Diplotype Concordance (Protocol 1): **40.90% (SAS)**, **44.80% (EUR)**.
    - Achieves **20% marker compression** over standard guidelines with zero loss in clinical actionability.
- **Protocol 2 Ambiguity Cliff:**
  - Panels lacking gene representation ($k=1$ to $3$) suffer 33.3% to 66.7% uncalled rates in strict pipelines.
  - At $k \ge 4$, all three genes have functional proxies, dropping uncalled rates to 0.00%.

---

## 3. Phase-Loss Stress Test (| -> /)
- **CYP2C19:**
  - EUR: 0 / 503 (0.00% shift)
  - SAS: 14 / 489 (**2.86% shift**)
- **SLCO1B1:**
  - EUR: 10 / 503 (1.99% shift, 9 ambiguity)
  - SAS: 44 / 489 (**9.00% shift**, 0 top ambiguity due to forced fallback)
- **Core Insight:** South Asian populations experience a 4.5-fold higher rate of phase-induced phenotype shifts in *SLCO1B1* compared to Europeans, driven by compound heterozygosity between c.388A>G (*37) and c.521T>C (*5).

---

## 4. Primary Outputs
- `results/extension/compression/panel_concordance_summary.tsv`
- `results/extension/compression/miss_rate_audit.tsv`
- `results/extension/compression/phase_stress_test_summary.tsv`
- `results/extension/compression/phase_stress_test.tsv`
