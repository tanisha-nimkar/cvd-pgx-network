# Extension Study v2.0 Audit Report: Denominator Refinement, Leak-Free LOCO & Phasing Resilience
**Date:** 2026-11-27  
**Branch:** `extension/pgx-compression`  
**Release Tag:** `ext-v2.0`  
**Software:** PharmCAT v3.4.0, Python 3.11, bcftools 1.25, pandas 3.1.1, scipy 1.15.2  

---

## 1. Executive Summary of Audited Corrections
Following complete diagnostic inspection, four critical analytical adjustments were implemented:
1. **Phenotype-Callable Denominators ($N_{\text{pheno}}$):** Filtered out unassigned-function alleles (*CYP2C19* \*40, *SLCO1B1* \*54), establishing complete-case denominators of $N_{\text{pheno}} = 431$ in South Asians and $499$ in Europeans.
2. **Statistically Significant Dose Jump & Regional Heterogeneity:**
   - 10.6-fold jump in clopidogrel + atorvastatin alerts (0.46% at 40 mg $\rightarrow$ 4.87% at 80 mg in SAS; Fisher's exact $p = 5.38 \times 10^{-5}$, OR = 10.99).
   - Significant intra-SAS regional divergence at 80 mg: GIH (0.00%, 0/86) vs. ITU (7.87%, 7/89; Fisher's exact $p = 0.0139$).
3. **Leak-Free 5-Fold LOCO Cross-Validation:** Filtering candidate sites strictly inside training splits yielded an empirical mean pairwise Jaccard stability of **$J = 0.8667$** across all 5 folds.
4. **GRCh38 Consensus Fix & Actionability Parity:** Resolved the inverted reference allele trap at `rs3758581` by applying the functional \*1 wild-type consensus (G|G). Frontier k=4 achieved **80.91% SAS / 90.19% EUR actionability concordance**, matching the 5-marker clinical baseline (80.98% SAS / 90.39% EUR), securing **20% marker compression**.
5. **Phase-Loss Biological Resilience:** String-normalization verified that unphased calling produces **0.00% phenotype shifts in SAS** and **1.59% in EUR**. While diplotypes swap (*5/*37 vs. *1/*15), CPIC activity scores buffer the change because both assignments map to Decreased Function.

---

## 2. Denominator Summary
- Total unrelated target genomes: $N = 992$ (489 SAS, 503 EUR)
- Diplotype-callable complete cases ($N_{\text{dip}}$): SAS = 479, EUR = 501
- Phenotype-callable complete cases ($N_{\text{pheno}}$): SAS = 431, EUR = 499
  - Uncalled / unassigned in SAS: 58 samples (9 uncalled *SLCO1B1*, 1 uncalled *CYP2C19*, 13 *CYP2C19* \*40, 35 *SLCO1B1* \*54/\*51)
  - Uncalled / indeterminate in EUR: 4 samples (2 uncalled *SLCO1B1*, 2 *SLCO1B1* \*19)

---

## 3. Audited Primary Outputs
- `results/extension/cooccurrence/scenario_A_atorvastatin_cooccurrence.tsv`
- `results/extension/cooccurrence/scenario_B_rosuvastatin_table5_cooccurrence.tsv`
- `results/extension/cooccurrence/cooccurrence_statistical_tests.tsv`
- `results/extension/compression/selected_panels.json`
- `results/extension/compression/sas_greedy_frontier_summary.tsv`
- `results/extension/compression/panel_concordance_summary.tsv`
- `results/extension/compression/phase_stress_test_summary.tsv`
- `results/extension/compression/miss_rate_audit.tsv`
- `results/extension/figures/fig1_callability_and_dose_jump.png`
- `results/extension/figures/fig2_pareto_and_loco_stability.png`
- `results/extension/figures/fig3_phase_loss_and_taxonomy.png`
