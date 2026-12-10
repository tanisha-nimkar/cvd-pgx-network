#!/usr/bin/env python3
"""
scripts/ext09d_discussion_gap_strip_v2.py
Compact, high-legibility Gap Analysis & Impact Strip (12.0 x 3.8 in @ 300 DPI)
designed to occupy slightly less than half of the Canva Discussion card.
Minimal numbers, oversized typography, and clear descriptive takeaways.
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
AMBER     = "#D97706"
SOFT_AMB  = "#FEF3C7"
TRACK_GR  = "#E2E8F0"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "text.color": SLATE_INK,
})

fig, ax = plt.subplots(figsize=(12.0, 3.8), dpi=300)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
fig.patch.set_facecolor("#FFFFFF")

def box(x, y, w, h, fc, ec="none", lw=1.6, r=0.025, z=2):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.004,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=z
    ))

# =========================================================================
# LEFT CARD: SOUTH ASIAN CATALOG GAP
# =========================================================================
box(0.008, 0.03, 0.480, 0.94, "#FFFFFF", "#FCD34D", lw=2.0, r=0.028, z=2)
# Top header bar
box(0.022, 0.78, 0.452, 0.14, DARK_TEAL, r=0.018, z=3)
ax.text(0.248, 0.85, "SOUTH ASIAN CATALOG GAP",
        ha="center", va="center", fontsize=13.5, fontweight="bold", color="#FFFFFF", zorder=4)

# Subtitle
ax.text(0.248, 0.70, "Uncalled Rate Across Evaluated Gene Calls",
        ha="center", va="center", fontsize=11.5, fontweight="bold", color=MUTED_INK, zorder=4)

# Clean chunky bars (SAS vs EUR)
bar_x, bar_w, bar_h = 0.095, 0.255, 0.095
# SAS
ax.text(0.032, 0.565, "SAS", fontsize=14, fontweight="bold", color=SLATE_INK, va="center", zorder=4)
box(bar_x, 0.52, bar_w, bar_h, TRACK_GR, r=0.014, z=3)
box(bar_x, 0.52, bar_w * (18.81 / 22.0), bar_h, AMBER, r=0.014, z=4)
ax.text(0.365, 0.565, "18.81%", fontsize=16.5, fontweight="bold", color=AMBER, va="center", zorder=4)

# EUR
ax.text(0.032, 0.415, "EUR", fontsize=14, fontweight="bold", color=MUTED_INK, va="center", zorder=4)
box(bar_x, 0.37, bar_w, bar_h, TRACK_GR, r=0.014, z=3)
box(bar_x, 0.37, bar_w * (9.28 / 22.0), bar_h, "#94A3B8", r=0.014, z=4)
ax.text(0.365, 0.415, "9.28%", fontsize=15.5, fontweight="bold", color=MUTED_INK, va="center", zorder=4)

# Descriptive takeaway box (big, readable prose)
box(0.022, 0.07, 0.452, 0.235, SOFT_AMB, "#FDE68A", lw=1.2, r=0.018, z=3)
ax.text(0.248, 0.188,
        "2× higher uncalled rate in South Asians—driven by\nalleles lacking CPIC function (CYP2C19 *40, SLCO1B1 *54).",
        ha="center", va="center", fontsize=11.6, fontweight="bold",
        color="#78350F", linespacing=1.38, zorder=4)

# =========================================================================
# RIGHT CARD: TARGETED ASSAY FEASIBILITY (PHASE RESILIENCE)
# =========================================================================
box(0.512, 0.03, 0.480, 0.94, "#FFFFFF", "#99D5CE", lw=2.0, r=0.028, z=2)
# Top header bar
box(0.526, 0.78, 0.452, 0.14, RICH_TEAL, r=0.018, z=3)
ax.text(0.752, 0.85, "PHASE RESILIENCE & ASSAY IMPACT",
        ha="center", va="center", fontsize=13.5, fontweight="bold", color="#FFFFFF", zorder=4)

# Subtitle
ax.text(0.752, 0.70, "Phenotype Shift When Haplotype Phase Is Removed",
        ha="center", va="center", fontsize=11.5, fontweight="bold", color=MUTED_INK, zorder=4)

# Clean chunky bars (SAS 0.00% vs EUR 1.59%)
rbar_x = 0.599
# SAS
ax.text(0.536, 0.565, "SAS", fontsize=14, fontweight="bold", color=SLATE_INK, va="center", zorder=4)
box(rbar_x, 0.52, bar_w, bar_h, TRACK_GR, r=0.014, z=3)
box(rbar_x, 0.52, 0.010, bar_h, MID_TEAL, r=0.005, z=4)
ax.text(0.869, 0.565, "0.00%", fontsize=16.5, fontweight="bold", color=MID_TEAL, va="center", zorder=4)

# EUR
ax.text(0.536, 0.415, "EUR", fontsize=14, fontweight="bold", color=MUTED_INK, va="center", zorder=4)
box(rbar_x, 0.37, bar_w, bar_h, TRACK_GR, r=0.014, z=3)
box(rbar_x, 0.37, bar_w * (1.59 / 2.2), bar_h, CRIMSON, r=0.014, z=4)
ax.text(0.869, 0.415, "1.59%", fontsize=15.5, fontweight="bold", color=CRIMSON, va="center", zorder=4)

# Descriptive takeaway box (big, readable prose)
box(0.526, 0.07, 0.452, 0.235, SOFT_TEAL, "#99D5CE", lw=1.2, r=0.018, z=3)
ax.text(0.752, 0.188,
        "CPIC activity scoring buffers strand swaps (*5/*37 ↔ *1/*15),\nsupporting reliable, low-cost unphased targeted panels.",
        ha="center", va="center", fontsize=11.6, fontweight="bold",
        color=DARK_TEAL, linespacing=1.38, zorder=4)

out_png = f"{OUT_DIR}/poster_sec4_gap_analysis_strip_v2.png"
out_svg = f"{OUT_DIR}/poster_sec4_gap_analysis_strip_v2.svg"
fig.savefig(out_png, dpi=300, bbox_inches="tight", pad_inches=0.04)
fig.savefig(out_svg, format="svg", bbox_inches="tight", pad_inches=0.04)
plt.close(fig)

print(f"[SUCCESS] Saved compact high-legibility strip -> {out_png}")
