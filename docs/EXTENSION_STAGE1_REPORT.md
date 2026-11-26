# Extension Stage 1 Closeout Report: Sample QC, Mask Auditing & Full-VCF Callability
**Date:** 2026-11-26  
**Branch:** `extension/pgx-compression`  
**Software:** PharmCAT v3.4.0, bcftools 1.25, bedtools 2.x, Python 3.11  

---

## 1. Objectives & Summary
Stage 1 filtered the 1000 Genomes 30× high-coverage release to canonical unrelated individuals, remote-sliced the three cardiovascular pharmacogenes (*CYP2C19*, *SLCO1B1*, *ABCG2*), audited missing core allele-defining coordinates against the GRCh38 strict accessibility mask, and executed full-cohort paired PharmCAT calling across Mode 1 (Strict No-Call) and Mode 2 (Regionally Mask-Verified Reference).

---

## 2. Sample Filtering (Validation Gate V1)
- Source manifest: `data/raw/extension/integrated_call_samples.panel` (canonical 1000 Genomes Phase 3 unrelated release).
- Total unrelated individuals: **2,504**.
- Analyzed Target Cohort: **992 individuals**.
  - **South Asian (SAS, unpooled, N = 489):**
    - GIH (Gujarati Indians in Houston, USA; Indian-origin): 103
    - ITU (Indian Telugu in the UK; Indian-origin): 102
    - PJL (Punjabi in Lahore, Pakistan): 96
    - BEB (Bengali in Bangladesh): 86
    - STU (Sri Lankan Tamil in the UK): 102
  - **European Comparator (EUR, N = 503):** CEU (99), TSI (107), FIN (99), GBR (91), IBS (107).
- Verification: Gate V1 passed. Zero first-degree related pairs in denominators. Output: `results/extension/qc/cohort_counts.tsv`.

---

## 3. Genomic Locus Slicing & Strict Mask Audit (Validation Gate V2)
- Target Intervals (GRCh38):
  - *ABCG2*: chr4:88081171-88181171 (1 core site: rs2231142)
  - *CYP2C19*: chr10:94711900-94902914 (35 core sites)
  - *SLCO1B1*: chr12:21091575-21289158 (35 core sites)
  - Total core universe: **71 positions**.
- Observable Variants across 992 samples: **13,966 variants**.
- Absent Core Variant Audit (`missing_pgx_var.vcf`):
  - Total absent core sites across target genes: **34 positions** (*CYP2C19*: 19, *SLCO1B1*: 15, *ABCG2*: 0).
  - Intersected with official 1000 Genomes GRCh38 Strict Accessibility Mask (`20160622.allChr.mask.bed`):
    - **Inside Strict Mask (Monomorphic Reference): 30 positions** (15 in *SLCO1B1*, 15 in *CYP2C19*). Injected as `0|0` across all 992 samples to build Mode 2 (`full_mode2_maskref.vcf.bgz`, 67 total variants).
    - **Outside Strict Mask (Unverified No-Call): 4 positions** (chr10:94762755, 94762788, 94775453, 94780544 in *CYP2C19*). Retained as explicit no-calls (`./.`) in both Mode 1 and Mode 2.
- Verification: Gate V2 passed. Zero unresolved `PCATxREF` flags. Output: `results/extension/qc/mask_and_missingness_audit.tsv`.

---

## 4. PharmCAT Full Callability & Concordance
- Tool: `tools/pharmcat-3.4.0/pharmcat.jar` (single multi-sample invocation per mode, `-rs CPIC -reporterJson -reporterCallsOnlyTsv`).
- Runtime: Mode 1 = 31.6s, Mode 2 = 35.3s on 8 GB WSL2.
- Key Results:
  - **Mode 1 SLCO1B1 Ambiguity Trap:** Variant-only calling resulted in massive population-asymmetric diplotype ambiguity: **32.92% unambiguous in SAS** vs **85.49% in EUR**, driven by unsequenced *SLCO1B1* `*42/*52/*56` defining sites tying with common `*37` (c.388A>G) carriers.
  - **Mode 2 Recovery:** Mask-verified reference injection restored unambiguous calling to **98.16% in SAS (480/489)** and **99.60% in EUR (501/503)** with zero top-level ambiguity.
  - **Complete-case denominators confirmed:** *CYP2C19* (SAS: 488, EUR: 503); *SLCO1B1* (SAS: 480, EUR: 501); *ABCG2* (SAS: 489, EUR: 503).
- Outputs: `results/extension/qc/pharmcat_calls_mode1_strict.tsv`, `results/extension/qc/pharmcat_calls_mode2_maskref.tsv`, `results/extension/qc/pharmcat_callability_audit.tsv`, `results/extension/qc/mode1_vs_mode2_concordance.tsv`.
