# Canonical Audit Ledger — PGxEvidence v0.1 (992-Genome 1000G GRCh38 Benchmark)

> **Disclaimer:** Research interpretation audit on non-clinical 1000 Genomes reference samples. Provisional resource-mask assignments (`reference_assumed`) reflect an input policy and do not establish sample-level genotype correctness.

## 1. Frozen Input Provenance (SHA-256)
- **Mode 1 VCF:** `data/processed/extension/full_mode1_strict.vcf.bgz` (`sha256: 69563cb5391ddbaf...`)
- **VCF Type & Samples:** `gvcf` (`N = 992` unrelated GRCh38 genomes)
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
| HG00148 | EUR | GBR | `*1/*19` | `Indeterminate` | False | `resolved_under_provisional_reference_assumption` |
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
