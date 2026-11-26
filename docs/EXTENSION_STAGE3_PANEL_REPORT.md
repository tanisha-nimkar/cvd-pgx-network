# Extension Stage 3 Report (Part 1): Lexicographic Max-Min Panel Optimization
**Date:** 2026-11-26  
**Branch:** `extension/pgx-compression`  
**Software:** Python 3.11, bcftools 1.25, pandas 3.1.1  

---

## 1. Candidate Universe & Optimization Design
- Candidate polymorphic sites in Mode 2 VCF (MAF > 0):
  - **SAS (U_cand_SAS): 17 sites** (*CYP2C19*: 9, *SLCO1B1*: 7, *ABCG2*: 1)
  - **EUR (U_cand_EUR): 13 sites** (*CYP2C19*: 7, *SLCO1B1*: 5, *ABCG2*: 1)
- Objective: True lexicographical max-min greedy optimization maximizing worst-case cohort-and-gene recommendation concordance floor, with tie-breaking via 2nd-lowest floor, mean concordance, and genomic position.

---

## 2. Selected SAS Pareto Frontier
- **k=1:** `chr10:94781859:G:A` (*CYP2C19* \*2, rs4244285) -> Min floor: **89.22%**, Mean conc: **96.36%**
- **k=2:** `chr12:21178615:T:C` (*SLCO1B1* \*5, rs4149056) -> Min floor: **96.51%**, Mean conc: **98.82%**
- **k=3:** `chr10:94780653:G:A` (*CYP2C19* \*3, rs4986893) -> Min floor: **98.04%**, Mean conc: **99.25%**
- **k=4:** `chr4:88131171:G:T` (*ABCG2* Q141K, rs2231142) -> Min floor: **98.04%**, Mean conc: **99.39%**
- **k=5:** `chr10:94761900:C:T` (*CYP2C19* \*17, rs12248560) -> Min floor: **98.04%**, Mean conc: **99.39%**

---

## 3. Cross-Cohort Stability (LOCO)
- 5-Fold Leave-One-Cohort-Out holdouts across GIH, ITU, PJL, BEB, and STU selected identical top-5 marker sets.
- **Pairwise Jaccard stability = 1.0 (100%)** across all held-out training rotations.
