#!/usr/bin/env python3
"""
scripts/ext09k_abstract_schematic.py
Generates a wide, poster-legible 4-stage Schematic Graphical Abstract
(12.0 x 3.2 in @ 300 DPI) harmonized to Petrol-Teal / Mist-Teal / Warm Ochre.
"""

import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT_DIR = "results/extension/poster_assets/center_seaborn_pub"
os.makedirs(OUT_DIR, exist_ok=True)

PETROL_DARK = "#1B4F5C"
PETROL_MID  = "#2B7A8C"
MIST_BG     = "#EEF6F8"
MIST_BORDER = "#9ECAD3"
OCHRE_MAIN  = "#C87A19"
OCHRE_SOFT  = "#FDF4E7"
OCHRE_EDGE  = "#E5B472"
SLATE_DARK  = "#1E293B"
SLATE_MID   = "#475569"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
})

fig, ax = plt.subplots(figsize=(12.0, 3.2), dpi=300)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
fig.patch.set_facecolor("#FFFFFF")

def card(x, y, w, h, fc, ec, lw=2.0, r=0.025, z=2):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.004,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=z
    ))

stages = [
    {
        "x": 0.012, "hdr": "1. COHORT & MASK QC", "hc": PETROL_DARK,
        "bg": "#FFFFFF", "ec": MIST_BORDER,
        "big": "32.9% → 98.2%", "big_c": PETROL_DARK,
        "sub": "Unambiguous SLCO1B1 calls",
        "foot": "992 WGS (489 SAS · 503 EUR)\nGRCh38 strict-mask audit"
    },
    {
        "x": 0.262, "hdr": "2. DOSE & ANCESTRY", "hc": OCHRE_MAIN,
        "bg": OCHRE_SOFT, "ec": OCHRE_EDGE,
        "big": "10.5× Surge", "big_c": OCHRE_MAIN,
        "sub": "Atorvastatin 40 → 80 mg",
        "foot": "ITU 7.87% vs. GIH 0.00%\n(p = 0.0139 · unpooled SAS)"
    },
    {
        "x": 0.512, "hdr": "3. PANEL & PHASE", "hc": PETROL_MID,
        "bg": MIST_BG, "ec": MIST_BORDER,
        "big": "80.91% Parity", "big_c": PETROL_DARK,
        "sub": "4-Marker ≈ 5-Marker (80.98%)",
        "foot": "0.00% SAS phase-loss shift\n5-Fold LOCO stability J = 0.87"
    },
    {
        "x": 0.762, "hdr": "4. CATALOG GAP", "hc": SLATE_DARK,
        "bg": "#F8FAFC", "ec": "#CBD5E1",
        "big": "18.81% Uncalled", "big_c": SLATE_DARK,
        "sub": "2× higher than EUR (9.28%)",
        "foot": "Unassigned alleles (*40, *54)\nGuides functional assay priorities"
    },
]

w = 0.226
for idx, s in enumerate(stages):
    x = s["x"]
    # Soft drop shadow
    card(x + 0.003, 0.032, w, 0.92, "#1B4F5C", "none", lw=0, r=0.025, z=1)
    ax.patches[-1].set_alpha(0.06)

    # Main card
    card(x, 0.05, w, 0.91, s["bg"], s["ec"], lw=2.0, r=0.025, z=2)
    # Header pill
    card(x + 0.008, 0.78, w - 0.016, 0.14, s["hc"], s["hc"], lw=0, r=0.018, z=3)
    ax.text(x + w/2, 0.85, s["hdr"], ha="center", va="center",
            fontsize=11.0, fontweight="bold", color="#FFFFFF", zorder=4)

    # Big headline metric
    ax.text(x + w/2, 0.58, s["big"], ha="center", va="center",
            fontsize=18.5, fontweight="bold", color=s["big_c"], zorder=4)
    # Subtitle
    ax.text(x + w/2, 0.41, s["sub"], ha="center", va="center",
            fontsize=10.5, fontweight="bold", color=SLATE_DARK, zorder=4)
    # Divider
    ax.plot([x + 0.02, x + w - 0.02], [0.32, 0.32], color=s["ec"], lw=1.2, zorder=3)
    # Footer detail
    ax.text(x + w/2, 0.18, s["foot"], ha="center", va="center",
            fontsize=9.6, fontweight="bold", color=SLATE_MID, linespacing=1.35, zorder=4)

    # Connecting arrow to next stage
    if idx < 3:
        ax.annotate(
            "", xy=(x + w + 0.023, 0.50), xytext=(x + w + 0.001, 0.50),
            arrowprops=dict(arrowstyle="-|>", color=PETROL_DARK, lw=2.8, mutation_scale=18),
            zorder=5
        )

out_png = os.path.join(OUT_DIR, "abstract_schematic.png")
fig.savefig(out_png, dpi=300, bbox_inches="tight", pad_inches=0.04)
plt.close(fig)
print(f"[OK] Saved Schematic Abstract -> {out_png}")
