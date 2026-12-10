# Canonical Audit Ledger — PGxEvidence v0.1 (992-Genome 1000G GRCh38 Benchmark)

> **Disclaimer:** Research interpretation audit on non-clinical 1000 Genomes reference samples. Provisional resource-mask assignments (`reference_assumed`) reflect an input policy and do not establish sample-level genotype correctness.

## 1. Frozen Input Provenance (SHA-256)
- **Mode 1 VCF:** `data/processed/extension/full_mode1_strict.vcf.bgz` (`sha256: 69563cb5391ddbaf...`)
- **VCF Type & Samples:** `multi_sample_vcf` (`N = 992` unrelated GRCh38 genomes)
- **Locked Required Sites:** `audit_ledger/required_sites_grch38.tsv` (`71` sites; `sha256: 90acafe77a44bdca...`)
- **GRCh38 Strict Mask:** `data/raw/extension/20160622.allChr.mask.bed` (`sha256: c40df20a1f55dca8...`)
- **Reference FASTA:** `tools/pharmcat-3.4.0/reference.fna.bgz` (100% REF base concordance verified at all `71` required coordinates)

## 2. Locked Required-Site & Mask Audit Summary (71 Core Sites)
| Gene | Total Core Sites | Observed in VCF | Absent (In Strict Mask) | Absent (Outside Strict Mask) |
| :--- | :---: | :---: | :---: | :---: |
| `ABCG2` | 1 | 1 | 0 | 0 |
| `CYP2C19` | 35 | 16 | 15 | 4 |
| `SLCO1B1` | 35 | 20 | 15 | 0 |
| **Total** | **71** | **37** | **30** | **4** |

- **Provisional Scenario (`simulate-reference-assignment`):** Marked `29,760` sample-site records as `reference_assumed` (`30 sites × 992 samples`). All `3,968` records at the 4 mask-inaccessible `CYP2C19` sites remained `absent_in_vcf`.

## 3. SLCO1B1 Interpretability by Superpopulation (Exact Denominators)
### Mode 1 (Audit-Only Variant-Only VCF)
| Superpopulation | N | Unambiguous Diplotype | Guideline Scope Resolved |
| :--- | :---: | :---: | :---: |
| EUR | 503 | 430 (85.49%) | 429 (85.29%) |
| SAS | 489 | 161 (32.92%) | 171 (34.97%) |

### Mode 2 (Explicit Provisional Resource-Mask Scenario — Input Policy Only)
| Superpopulation | N | Unambiguous Diplotype | Guideline Scope Resolved |
| :--- | :---: | :---: | :---: |
| EUR | 503 | 501 (99.60%) | 500 (99.40%) |
| SAS | 489 | 480 (98.16%) | 480 (98.16%) |

## 4. Exact Accounting of Mode 2 SLCO1B1 `not_evaluable` Samples (N = 12)
| SampleID | Superpop | Pop | Diplotype | Phenotype | Is_Uncalled | Reason |
| :--- | :---: | :---: | :--- | :--- | :---: | :--- |
| HG00148 | EUR | GBR | `*1/*19` | `Indeterminate` | False | `indeterminate_phenotype_uncertain_allele_function` |
| HG02219 | EUR | IBS | `NOT_CALLED` | `NOT_CALLED` | True | `unassigned_or_uncallable_allele_complete_sites` |
| HG03714 | SAS | ITU | `NOT_CALLED` | `NOT_CALLED` | True | `unassigned_or_uncallable_allele_complete_sites` |
| HG03745 | SAS | STU | `NOT_CALLED` | `NOT_CALLED` | True | `unassigned_or_uncallable_allele_complete_sites` |
| HG03902 | SAS | BEB | `NOT_CALLED` | `NOT_CALLED` | True | `unassigned_or_uncallable_allele_complete_sites` |
| HG03950 | SAS | STU | `NOT_CALLED` | `NOT_CALLED` | True | `unassigned_or_uncallable_allele_complete_sites` |
| HG03977 | SAS | ITU | `NOT_CALLED` | `NOT_CALLED` | True | `unassigned_or_uncallable_allele_complete_sites` |
| HG04176 | SAS | BEB | `NOT_CALLED` | `NOT_CALLED` | True | `unassigned_or_uncallable_allele_complete_sites` |
| NA11919 | EUR | CEU | `NOT_CALLED` | `NOT_CALLED` | True | `unassigned_or_uncallable_allele_complete_sites` |
| NA20868 | SAS | GIH | `NOT_CALLED` | `NOT_CALLED` | True | `unassigned_or_uncallable_allele_complete_sites` |
| NA20894 | SAS | GIH | `NOT_CALLED` | `NOT_CALLED` | True | `unassigned_or_uncallable_allele_complete_sites` |
| NA21092 | SAS | GIH | `NOT_CALLED` | `NOT_CALLED` | True | `unassigned_or_uncallable_allele_complete_sites` |

## 5. Showcase Backward Provenance Trace (`HG00097` — `SLCO1B1` + `atorvastatin`)
- **Mode 1 (`audit-only`):** `not_evaluable` | `obs=20/35 | assumed=0 | absent=15 | nocall=0 | phase=source_phased_partial`
- **Mode 2 (`resource-mask-provisional`):** `recommendation_resolved` (`Decreased Function`) | `obs=20/35 | assumed=15 | absent=0 | nocall=0 | phase=source_phased`

## 6. Drug-Specific Denominators, Paired Exact McNemar & H2b Omnibus Audit (SAS, Mode 2)

### A. Decomposition of the 58 SAS Exclusions (Disjoint: 14 CYP2C19 + 44 SLCO1B1)
| Gene | Total SAS | Phenotype Resolved | Diplotype Uncalled | Diplotype Called, Phenotype Unresolved (Catalogue / Uncertain Function) |
| :--- | :---: | :---: | :---: | :---: |
| `CYP2C19` | 489 | 475 | 1 | 13 |
| `SLCO1B1` | 489 | 445 | 9 | 35 |
| `ABCG2` | 489 | 489 | 0 | 0 |

### B. Paired Exact McNemar Scenario Transitions (SAS)
| Endpoint | Callable N | 40 mg | 80 mg | Paired 2×2 (Neither / 80-Only / 40-Only / Both) | Paired Diff (95% CI) | Exact McNemar p |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Standalone Atorvastatin (`SLCO1B1`) | 445 | 2 (0.45%) | 38 (8.54%) | 407 / 36 / 0 / 2 | +8.09 pp (5.56–10.62) | 2.91 × 10⁻¹¹ |
| Dual Clopidogrel + Atorvastatin (`CYP2C19` & `SLCO1B1`) | 431 | 2 (0.46%) | 21 (4.87%) | 410 / 19 / 0 / 2 | +4.41 pp (2.47–6.35) | 3.82 × 10⁻⁶ |

### C. H2b Three-Part Omnibus Cohort Heterogeneity Across 5 Unpooled SAS Groups
- **Part 1 (Dual-gene evaluability heterogeneity):** $\chi^2 = 4.236, p = 0.3750$ (no statistically significant callability bias across cohorts).
- **Part 2 (Standalone `SLCO1B1` 80 mg heterogeneity, `N = 445`):** $\chi^2 = 4.024, p = 0.4028$ (non-significant).
- **Part 3 (Dual 80 mg heterogeneity, `N = 431`):** $\chi^2 = 6.706, p = 0.1523$ (non-significant omnibus; descriptive spread ranges from `0.00%` in GIH [`0/86`] to `7.87%` in ITU [`7/89`], with nominal pairwise Fisher $p = 0.0139$ not surviving 10-pair multiplicity correction).

## 7. Gate 2 Remote CRAM Read-Level Pilot Decision (`NO-GO`)
- **Pilot Samples Tested:** `NA12878`, `HG03713`, `NA20845` (remote EBI HTTPS `.cram` streaming across the 2 tight gene spans `chr10:94762755-94852914` and `chr12:21141575-21239145`).
- **Observed Failures:**
  - `NA12878`: `Connection refused` after 3 `libcurl` retries (`4.3s`).
  - `NA20845`: `Could not retrieve index file` (`.crai`) after retries (`14.1s`).
  - `HG03713`: `sequence "chr10" not found` (`20.7s`).
- **Formal Gate Decision:** **`NO-GO`** for remote CRAM Mode 3 execution in `v0.1`. Mode 2 remains strictly labelled as a **provisional resource-mask reference-assignment scenario** (`reference_assumed`), not sample-level read-verified genotype accuracy. Read-level auditing (`audit-reads`) is deferred to `v0.3` with local/HPC CRAM or gVCF access.
