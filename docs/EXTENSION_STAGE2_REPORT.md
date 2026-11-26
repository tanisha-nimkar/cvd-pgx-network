# Extension Stage 2 Closeout Report: Dose-Stratified 2022 CPIC Co-Occurrence Audit
**Date:** 2026-11-26  
**Branch:** `extension/pgx-compression`  
**Software:** Python 3.11, pandas 3.1.1, numpy 2.4.6  

---

## 1. Objectives & Summary
Stage 2 evaluated the exact individual-level co-occurrence of 2022 CPIC recommendations across the 992 unrelated reference genomes under Mode 2 (Mask-Verified Reference truth callset), strictly separating high-intensity statin starting doses (Atorvastatin 40 vs 80 mg; Rosuvastatin Table 5 20 vs 40 mg) with zero composite scoring.

---

## 2. Complete-Case Denominators (Validation Gate V4)
- Total cohorts: 489 SAS, 503 EUR (992 total).
- Single-Gene Callable Denominators:
  - *CYP2C19*: SAS = 488/489 (99.80%), EUR = 503/503 (100.0%)
  - *SLCO1B1*: SAS = 480/489 (98.16%), EUR = 501/503 (99.60%)
  - *ABCG2*: SAS = 489/489 (100.0%), EUR = 503/503 (100.0%)
- Dual-Therapy Complete-Case Denominators:
  - **Scenario A (Clopidogrel + Atorvastatin, N_A):** SAS = **479**, EUR = **501**
  - **Scenario B (Clopidogrel + Rosuvastatin Table 5, N_B):** SAS = **479**, EUR = **501**
- Verification: Gate V4 passed. All proportions report exact complete-case denominators and Wilson 95% confidence intervals.

---

## 3. Co-Occurrence Audit Results (Validation Gate V3)
### Scenario A: Clopidogrel (CYP2C19 IM/PM) + Atorvastatin (SLCO1B1 Decreased/Poor)
- **At 40 mg Target Dose:**
  - SAS (Pooled): **0.42% (2/479, 95% CI 0.11–1.51%)**
  - EUR (Comparator): **0.20% (1/501, 95% CI 0.04–1.12%)**
- **At 80 mg Target Dose:**
  - SAS (Pooled): **4.38% (21/479, 95% CI 2.89–6.61%)**
  - EUR (Comparator): **6.99% (35/501, 95% CI 5.07–9.56%)**
- **Unpooled SAS Heterogeneity at 80 mg:**
  - GIH (Gujarati Indians in Houston, USA): 0.00% (0/99, 95% CI 0.0–3.74%)
  - ITU (Indian Telugu in the UK): 7.00% (7/100, 95% CI 3.43–13.75%)
  - PJL (Punjabi in Lahore, Pakistan): 4.17% (4/96, 95% CI 1.63–10.23%)
  - BEB (Bengali in Bangladesh): 5.95% (5/84, 95% CI 2.57–13.19%)
  - STU (Sri Lankan Tamil in the UK): 5.00% (5/100, 95% CI 2.15–11.18%)

### Scenario B: Clopidogrel + Rosuvastatin (Combined SLCO1B1 x ABCG2 Table 5)
- **At 20 mg Target Dose:**
  - SAS (Pooled): **0.00% (0/479, 95% CI 0.0–0.80%)**
  - EUR (Comparator): **0.20% (1/501, 95% CI 0.04–1.12%)**
- **At 40 mg Target Dose:**
  - SAS (Pooled): **0.63% (3/479, 95% CI 0.21–1.83%)**
  - EUR (Comparator): **0.60% (3/501, 95% CI 0.20–1.75%)**
- Unpooled SAS at 40 mg: GIH 0%, ITU 1.00%, PJL 1.04%, BEB 0%, STU 1.00%.

---

## 4. Primary Outputs
- `results/extension/cooccurrence/single_gene_prevalence.tsv`
- `results/extension/cooccurrence/scenario_A_atorvastatin_cooccurrence.tsv`
- `results/extension/cooccurrence/scenario_B_rosuvastatin_table5_cooccurrence.tsv`
