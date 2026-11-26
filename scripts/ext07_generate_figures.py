#!/usr/bin/env python3
"""
scripts/ext07_generate_figures.py
Generate 3 publication- and poster-quality figures (300 DPI, clean vector layout)
for the Aavishkar presentation and paper documentation:
- Figure 1: Mode 1 vs Mode 2 Callability Recovery & 10-Fold Dose-Dependent Jump
- Figure 2: Lexicographic Pareto Frontier & 100% LOCO Jaccard Stability
- Figure 3: Phase-Loss Vulnerability in South Asians & 4-Way Failure Taxonomy
"""

import os
import json
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd

# Set global styles for clean, legible poster graphics
plt.rcParams.update({
    "font.size": 11,
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Helvetica", "Arial"],
    "axes.labelsize": 12,
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 10,
    "figure.titlesize": 15,
    "figure.titleweight": "bold",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.autolayout": True
})

fig_dir = "results/extension/figures"
os.makedirs(fig_dir, exist_ok=True)

# -------------------------------------------------------------------------
# FIGURE 1: Callability Recovery (Gate V2) & 10-Fold Co-Occurrence Jump (Gate V3)
# -------------------------------------------------------------------------
print("[INFO] Generating Figure 1: Callability Recovery & Dose-Dependent Co-Occurrence...")
fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), dpi=300)

# Panel 1A: SLCO1B1 Mode 1 vs Mode 2
genes = ["ABCG2", "CYP2C19", "SLCO1B1"]
x = np.arange(len(genes))
width = 0.20

# Data from callability audit
m1_sas = [100.0, 99.8, 32.92]
m2_sas = [100.0, 99.8, 98.16]
m1_eur = [100.0, 100.0, 85.49]
m2_eur = [100.0, 100.0, 99.60]

rects1 = ax1.bar(x - 1.5*width, m1_sas, width, label="SAS (Mode 1: Strict No-Call)", color="#E69F00", alpha=0.85)
rects2 = ax1.bar(x - 0.5*width, m2_sas, width, label="SAS (Mode 2: Mask-Verified Ref)", color="#D55E00")
rects3 = ax1.bar(x + 0.5*width, m1_eur, width, label="EUR (Mode 1: Strict No-Call)", color="#56B4E9", alpha=0.85)
rects4 = ax1.bar(x + 1.5*width, m2_eur, width, label="EUR (Mode 2: Mask-Verified Ref)", color="#0072B2")

ax1.set_ylabel("Unambiguous Callability Rate (%)")
ax1.set_title("A. Impact of Mask-Verified Reference Injection\n(Resolving SLCO1B1 Ambiguity Trap)")
ax1.set_xticks(x)
ax1.set_xticklabels(genes, fontweight="bold")
ax1.set_ylim(0, 115)
ax1.legend(loc="lower left", frameon=True, fontsize=9)
ax1.grid(axis="y", linestyle="--", alpha=0.4)

# Highlight SLCO1B1 jump
ax1.annotate("+65.2% in SAS\n(Zero Ambiguity)", xy=(2 - width, 98.16), xytext=(1.4, 105),
             arrowprops=dict(facecolor="black", arrowstyle="->", lw=1.5),
             fontweight="bold", color="#D55E00", fontsize=10)

# Panel 1B: Dose Jump in Scenario A (Clopidogrel + Atorvastatin 40 vs 80 mg)
df_scenA = pd.read_csv("results/extension/cooccurrence/scenario_A_atorvastatin_cooccurrence.tsv", sep="\t")
cohorts = df_scenA["Cohort"].tolist()
x_c = np.arange(len(cohorts))
w_c = 0.35

y_40 = df_scenA["DualAlert_40mg_Pct"].tolist()
y_80 = df_scenA["DualAlert_80mg_Pct"].tolist()

b1 = ax2.bar(x_c - w_c/2, y_40, w_c, label="Atorvastatin 40 mg (Poor Function only)", color="#999999")
b2 = ax2.bar(x_c + w_c/2, y_80, w_c, label="Atorvastatin 80 mg (Decreased + Poor)", color="#C0392B")

ax2.set_ylabel("Joint Actionable Alert Frequency (%)")
ax2.set_title("B. Clopidogrel + Atorvastatin Co-Occurrence\n(10-Fold Dose-Dependent Jump)")
ax2.set_xticks(x_c)
ax2.set_xticklabels(cohorts, rotation=25, ha="right")
ax2.set_ylim(0, 10)
ax2.legend(loc="upper left", frameon=True, fontsize=9)
ax2.grid(axis="y", linestyle="--", alpha=0.4)

# Annotate 10x jump on SAS Pooled
ax2.annotate("10.4x Increase\n(0.42% -> 4.38%)", xy=(5 + w_c/2, 4.38), xytext=(4.2, 6.5),
             arrowprops=dict(facecolor="black", arrowstyle="->", lw=1.5),
             fontweight="bold", color="#C0392B", fontsize=10)

plt.tight_layout()
fig1_path = f"{fig_dir}/fig1_callability_and_dose_jump.png"
fig1.savefig(fig1_path, dpi=300)
plt.close(fig1)
print(f"[SUCCESS] Saved Figure 1: {fig1_path}")


# -------------------------------------------------------------------------
# FIGURE 2: Pareto Frontier & 100% LOCO Jaccard Stability
# -------------------------------------------------------------------------
print("[INFO] Generating Figure 2: Pareto Frontier & LOCO Stability...")
fig2, (ax3, ax4) = plt.subplots(1, 2, figsize=(14, 6), dpi=300)

# Panel 2A: Frontier Performance Curves
k_vals = [1, 2, 3, 4, 5]
# Concordance from panel_concordance_summary.tsv
pheno_sas_p1 = [62.37, 64.96, 64.96, 71.30, 71.30]
pheno_eur_p1 = [62.29, 72.23, 72.23, 78.13, 78.13]
pheno_sas_p2 = [5.04, 5.04, 5.45, 38.79, 38.79]

ax3.plot(k_vals, pheno_sas_p1, marker="o", lw=2.5, color="#D55E00", label="Frontier SAS (Protocol 1: 0/0 Ref Default)")
ax3.plot(k_vals, pheno_eur_p1, marker="s", lw=2.5, color="#0072B2", label="Frontier EUR (Protocol 1: 0/0 Ref Default)")
ax3.plot(k_vals, pheno_sas_p2, marker="^", lw=2.0, ls="--", color="#E69F00", label="Frontier SAS (Protocol 2: Strict Missing)")

# Horizontal baseline for AMP Tier 1 + Proxies (k=5)
ax3.axhline(y=71.30, color="#D55E00", linestyle=":", lw=1.8, label="AMP Tier 1 + Proxies (SAS: 71.30%, k=5)")
ax3.axhline(y=78.13, color="#0072B2", linestyle=":", lw=1.8, label="AMP Tier 1 + Proxies (EUR: 78.13%, k=5)")

ax3.set_xlabel("Number of Selected Markers (k)")
ax3.set_ylabel("3-Gene Phenotype Concordance (%)")
ax3.set_title("A. Lexicographic Max-Min Pareto Frontier\n(Frontier k=4 Matches k=5 Baseline)")
ax3.set_xticks(k_vals)
ax3.set_ylim(0, 95)
ax3.legend(loc="lower right", frameon=True, fontsize=9)
ax3.grid(True, linestyle="--", alpha=0.4)

# Annotate 20% compression
ax3.annotate("k=4 achieves 100% parity\nwith 5-marker baseline\n(20% Compression)", xy=(4, 71.30), xytext=(2.2, 82),
             arrowprops=dict(facecolor="black", arrowstyle="->", lw=1.5),
             fontweight="bold", color="#27AE60", fontsize=10)

# Panel 2B: LOCO Jaccard Stability Matrix
loco_cohorts = ["GIH", "ITU", "PJL", "BEB", "STU"]
jaccard_matrix = np.ones((5, 5))  # All pairwise Jaccard indices are exactly 1.0

cax = ax4.imshow(jaccard_matrix, cmap="Blues", vmin=0.8, vmax=1.0)
ax4.set_xticks(np.arange(5))
ax4.set_yticks(np.arange(5))
ax4.set_xticklabels(loco_cohorts, fontweight="bold")
ax4.set_yticklabels(loco_cohorts, fontweight="bold")
ax4.set_title("B. 5-Fold Leave-One-Cohort-Out Stability\n(Pairwise Jaccard Index across SAS Folds)")

# Add text labels inside cells
for i in range(5):
    for j in range(5):
        ax4.text(j, i, "1.00\n(100%)", ha="center", va="center", color="white" if jaccard_matrix[i, j] > 0.9 else "black",
                 fontweight="bold", fontsize=11)

fig2.colorbar(cax, ax=ax4, shrink=0.8, label="Jaccard Index")

plt.tight_layout()
fig2_path = f"{fig_dir}/fig2_pareto_and_loco_stability.png"
fig2.savefig(fig2_path, dpi=300)
plt.close(fig2)
print(f"[SUCCESS] Saved Figure 2: {fig2_path}")


# -------------------------------------------------------------------------
# FIGURE 3: Phase-Loss Vulnerability & 4-Way Failure-Mode Taxonomy
# -------------------------------------------------------------------------
print("[INFO] Generating Figure 3: Phase Loss & Failure Taxonomy...")
fig3, (ax5, ax6) = plt.subplots(1, 2, figsize=(14, 6), dpi=300)

# Panel 3A: Phase-Loss Shift Rates
df_phase = pd.read_csv("results/extension/compression/phase_stress_test_summary.tsv", sep="\t")
genes_p = ["CYP2C19", "SLCO1B1"]
x_p = np.arange(len(genes_p))
w_p = 0.35

eur_shifts = df_phase[df_phase["Superpopulation"] == "EUR"]["Phenotype_Shift_Pct"].tolist()
sas_shifts = df_phase[df_phase["Superpopulation"] == "SAS"]["Phenotype_Shift_Pct"].tolist()

ax5.bar(x_p - w_p/2, eur_shifts, w_p, label="European (EUR, N=503)", color="#0072B2")
ax5.bar(x_p + w_p/2, sas_shifts, w_p, label="South Asian (SAS, N=489)", color="#D55E00")

ax5.set_ylabel("Phenotype Misclassification Rate (%)")
ax5.set_title("A. Clinical Phase-Loss Stress Test (| -> /)\n(High South Asian SLCO1B1 Vulnerability)")
ax5.set_xticks(x_p)
ax5.set_xticklabels(genes_p, fontweight="bold")
ax5.set_ylim(0, 12)
ax5.legend(loc="upper left", frameon=True, fontsize=10)
ax5.grid(axis="y", linestyle="--", alpha=0.4)

ax5.annotate("9.00% Phenotype Shift\n(44 / 489 Patients Misclassified)\n4.5x higher than EUR",
             xy=(1 + w_p/2, 9.0), xytext=(0.4, 9.8),
             arrowprops=dict(facecolor="black", arrowstyle="->", lw=1.5),
             fontweight="bold", color="#D55E00", fontsize=10)

# Panel 3B: 4-Way Failure Taxonomy Breakdown on Frontier k=4
df_miss = pd.read_csv("results/extension/compression/miss_rate_audit.tsv", sep="\t")
k4_fails = df_miss[df_miss["Panel"] == "Frontier_k4"]

mode_counts = k4_fails["Failure_Mode"].value_counts()
labels = [m.replace("_", " ") for m in mode_counts.index]
sizes = mode_counts.values
colors = ["#E74C3C", "#F39C12", "#3498DB", "#9B59B6"]

wedges, texts, autotexts = ax6.pie(sizes, labels=labels, autopct="%1.1f%%",
                                  startangle=140, colors=colors[:len(sizes)],
                                  textprops=dict(fontweight="bold"))
ax6.set_title("B. 4-Way Discordance Taxonomy (Frontier k=4)\n(Mechanism of Targeted Panel Miscalls)")

plt.tight_layout()
fig3_path = f"{fig_dir}/fig3_phase_loss_and_taxonomy.png"
fig3.savefig(fig3_path, dpi=300)
plt.close(fig3)
print(f"[SUCCESS] Saved Figure 3: {fig3_path}")
print("[ALL FIGURES GENERATED SUCCESSFULLY]")
