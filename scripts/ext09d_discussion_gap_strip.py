#!/usr/bin/env python3
"""
scripts/ext09d_discussion_gap_strip.py
Generates an ultra-clean, high-resolution (300 DPI) Gap Analysis & Impact Strip
designed to sit directly underneath the 3 Discussion bullets on Canva.
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

OUT_DIR = "results/extension/poster_assets"
os.makedirs(OUT_DIR, exist_ok=True)

DARK_TEAL = "#0B3D3E"
RICH_TEAL = "#115E59"
MID_TEAL  = "#0D9488"
SOFT_TEAL = "#E6F4F1"
SLATE_INK = "#0F172A"
MUTED_INK = "#475569"
CRIMSON   = "#BE123C"
SOFT_CRIM = "#FFE4E6"
AMBER     = "#D97706"
SOFT_AMB  = "#FEF3C7"
BORDER    = "#B8DBD7"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Inter", "DejaVu Sans", "Arial", "Helvetica"],
    "text.color": SLATE_INK,
})

# Dimensions: 12.0 in x 4.8 in (Wide strip for Canva card base)
fig, ax = plt.subplots(figsize=(12.0, 4.8), dpi=300)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
fig.patch.set_facecolor("#FFFFFF")

def draw_card(x, y, w, h, fc, ec, lw=1.6, r=0.03):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.005,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2
    ))

# Outer framing container
draw_card(0.01, 0.02, 0.98, 0.96, "#FFFFFF", BORDER, lw=1.8, r=0.02)

# =========================================================================
# LEFT HALF: GENOMIC CATALOG GAP (18.81% SAS vs 9.28% EUR)
# =========================================================================
draw_card(0.025, 0.05, 0.465, 0.90, "#F8FAFC", "#CBD5E1", lw=1.2, r=0.02)

# Header pill
draw_card(0.04, 0.83, 0.435, 0.09, DARK_TEAL, DARK_TEAL, lw=0, r=0.015)
ax.text(0.257, 0.875, "GAP ANALYSIS: PHARMACOGENETIC CATALOG BLIND SPOT",
        ha="center", va="center", fontsize=9.2, fontweight="bold", color="#FFFFFF", zorder=4)

# Subtitle
ax.text(0.257, 0.785, "Uncalled Rate Across Evaluated Loci (Protocol 1)",
        ha="center", va="center", fontsize=9.5, fontweight="bold", color=SLATE_INK, zorder=4)

# Comparative Bars (SAS vs EUR)
ax.text(0.05, 0.70, "SAS (n=1467 calls)", fontsize=8.8, fontweight="bold", color=SLATE_INK)
ax.add_patch(patches.Rectangle((0.19, 0.67), 0.28, 0.05, fc="#E2E8F0", zorder=3))
ax.add_patch(patches.Rectangle((0.19, 0.67), 0.28 * (18.81 / 25.0), 0.05, fc=AMBER, zorder=4))
ax.text(0.405, 0.695, "18.81%", fontsize=9.5, fontweight="bold", color=AMBER, va="center")

ax.text(0.05, 0.61, "EUR (n=1509 calls)", fontsize=8.8, fontweight="bold", color=MUTED_INK)
ax.add_patch(patches.Rectangle((0.19, 0.58), 0.28, 0.05, fc="#E2E8F0", zorder=3))
ax.add_patch(patches.Rectangle((0.19, 0.58), 0.28 * (9.28 / 25.0), 0.05, fc=MUTED_INK, zorder=4))
ax.text(0.305, 0.605, "9.28%", fontsize=9.5, fontweight="bold", color=MUTED_INK, va="center")

# Drivers Box inside Left Panel
draw_card(0.04, 0.08, 0.435, 0.46, SOFT_AMB, "#FDE68A", lw=1.0, r=0.015)
ax.text(0.257, 0.49, "Drivers of the 18.81% Ceiling in South Asians:",
        ha="center", va="center", fontsize=8.8, fontweight="bold", color="#92400E", zorder=4)

drivers = [
    ("SLCO1B1 *54 / *51", "35 genomes (7.16%)", "No CPIC clinical function assigned"),
    ("CYP2C19 *40", "13 genomes (2.66%)", "Uncharacterized loss-of-function candidate"),
    ("Novel rs11045852", "9 genomes (1.84%)", "Unphased core mismatch (true no-call)"),
]

for idx, (allele, count, note) in enumerate(drivers):
    yy = 0.40 - idx * 0.125
    ax.add_patch(patches.Circle((0.065, yy + 0.02), 0.011, fc=AMBER, ec="none", zorder=4))
    ax.text(0.085, yy + 0.02, allele, fontsize=8.8, fontweight="bold", color=SLATE_INK, va="center")
    ax.text(0.455, yy + 0.02, count, fontsize=8.5, fontweight="bold", color="#92400E", ha="right", va="center")
    ax.text(0.085, yy - 0.022, note, fontsize=7.8, color=MUTED_INK, va="center")

# =========================================================================
# RIGHT HALF: PHASE RESILIENCE & ASSAY FEASIBILITY (0.00% vs 1.59%)
# =========================================================================
draw_card(0.510, 0.05, 0.465, 0.90, "#F8FAFC", "#CBD5E1", lw=1.2, r=0.02)

# Header pill
draw_card(0.525, 0.83, 0.435, 0.09, RICH_TEAL, RICH_TEAL, lw=0, r=0.015)
ax.text(0.742, 0.875, "PHASE RESILIENCE: TARGETED ASSAY FEASIBILITY",
        ha="center", va="center", fontsize=9.2, fontweight="bold", color="#FFFFFF", zorder=4)

# Subtitle
ax.text(0.742, 0.785, "Phenotype Shift After Removing Haplotype Phase (| → /)",
        ha="center", va="center", fontsize=9.5, fontweight="bold", color=SLATE_INK, zorder=4)

# Comparative Bars (SAS vs EUR Phenotype Shift)
ax.text(0.535, 0.70, "SAS (n=489 genomes)", fontsize=8.8, fontweight="bold", color=SLATE_INK)
ax.add_patch(patches.Rectangle((0.68, 0.67), 0.27, 0.05, fc="#E2E8F0", zorder=3))
ax.add_patch(patches.Rectangle((0.68, 0.67), 0.004, 0.05, fc=MID_TEAL, zorder=4))
ax.text(0.705, 0.695, "0.00% (0 / 489)", fontsize=9.5, fontweight="bold", color=MID_TEAL, va="center")

ax.text(0.535, 0.61, "EUR (n=503 genomes)", fontsize=8.8, fontweight="bold", color=MUTED_INK)
ax.add_patch(patches.Rectangle((0.68, 0.58), 0.27, 0.05, fc="#E2E8F0", zorder=3))
ax.add_patch(patches.Rectangle((0.68, 0.58), 0.27 * (1.59 / 2.0), 0.05, fc=CRIMSON, zorder=4))
ax.text(0.905, 0.605, "1.59% (8 / 503)", fontsize=9.5, fontweight="bold", color=CRIMSON, va="center")

# Mechanism Box inside Right Panel
draw_card(0.525, 0.08, 0.435, 0.46, SOFT_TEAL, "#99D5CE", lw=1.0, r=0.015)
ax.text(0.742, 0.49, "Why South Asian Phenotypes Are 100% Preserved:",
        ha="center", va="center", fontsize=8.8, fontweight="bold", color=DARK_TEAL, zorder=4)

mechanisms = [
    ("SLCO1B1 *5/*37 ↔ *1/*15", "Diplotype swaps between chromosomes"),
    ("CPIC Activity Score = 0.5", "Both diplotypes carry identical functional scores"),
    ("Decreased Function Unchanged", "Zero clinical misdosing in unphased targeted PCR"),
]

for idx, (mech, detail) in enumerate(mechanisms):
    yy = 0.40 - idx * 0.125
    ax.add_patch(patches.Circle((0.550, yy + 0.02), 0.011, fc=MID_TEAL, ec="none", zorder=4))
    ax.text(0.570, yy + 0.02, mech, fontsize=8.8, fontweight="bold", color=SLATE_INK, va="center")
    ax.text(0.570, yy - 0.022, detail, fontsize=7.8, color=MUTED_INK, va="center")

out_png = f"{OUT_DIR}/poster_sec4_gap_analysis_strip.png"
fig.savefig(out_png, dpi=300, bbox_inches="tight", pad_inches=0.04)
out_svg = f"{OUT_DIR}/poster_sec4_gap_analysis_strip.svg"
fig.savefig(out_svg, format="svg", bbox_inches="tight", pad_inches=0.04)
plt.close(fig)

print(f"[SUCCESS] Saved Gap Analysis Strip -> {out_png}")
print(f"[SUCCESS] Saved SVG Vector -> {out_svg}")
