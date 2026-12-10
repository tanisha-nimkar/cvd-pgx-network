#!/usr/bin/env python3
"""
scripts/ext09l_pictorial_abstract_stages.py
Generates 5 standalone, print-ready (300 DPI) pictorial abstract stage graphics
with transparent outer margins for independent resizing and placement in Canva.

Outputs in results/extension/poster_assets/pictorial_stages/:
  - stage1_reference_genomes.png
  - stage2_annotation_mask_qc.png
  - stage3_dose_specific_alerts.png
  - stage4_panel_reduction.png
  - stage5_phase_and_gaps.png
  - all_stages_preview.png
"""

import os
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from matplotlib.patches import (
    FancyBboxPatch,
    FancyArrowPatch,
    Circle,
    Rectangle,
    Polygon,
)

OUT_DIR = "results/extension/poster_assets/pictorial_stages"
os.makedirs(OUT_DIR, exist_ok=True)

# Harmonized Biomedical Palette (Petrol Teal + Slate + Warm Ochre; zero harsh red)
PETROL_DARK = "#1B4F5C"
PETROL_MID  = "#2B7A8C"
PETROL_SOFT = "#3E92A4"
MIST_BG     = "#EEF6F8"
MIST_BORDER = "#9ECAD3"
OCHRE_MAIN  = "#C87A19"
OCHRE_SOFT  = "#FDF4E7"
OCHRE_EDGE  = "#E5B472"
SLATE_DARK  = "#1E293B"
SLATE_MID   = "#5B768A"
SLATE_MUTED = "#64748B"
SLATE_SOFT  = "#F1F5F9"
SLATE_LINE  = "#CBD5E1"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "mathtext.fontset": "dejavusans",
    "text.color": SLATE_DARK,
})


def new_card(w, h, title, tag):
    """Creates an equal-aspect inch-grid canvas with a clean rounded journal card."""
    fig = plt.figure(figsize=(w, h), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    # Subtle outer card surface (rounded corners, transparent outside)
    rbox(ax, 0.06, 0.06, w - 0.12, h - 0.12, fc="#FFFFFF", ec=MIST_BORDER, lw=2.0, r=0.16, z=1)

    # Top petrol-teal header band
    hdr_h = 0.56
    hdr_y = h - 0.06 - hdr_h
    rbox(ax, 0.06, hdr_y, w - 0.12, hdr_h, fc=PETROL_DARK, ec=PETROL_DARK, lw=0, r=0.14, z=2)
    # Square off bottom corners of header band cleanly
    ax.add_patch(Rectangle((0.06, hdr_y), w - 0.12, 0.16, fc=PETROL_DARK, ec="none", zorder=2))
    ax.plot([0.08, w - 0.08], [hdr_y, hdr_y], color=MIST_BORDER, lw=1.4, zorder=3)

    ax.text(0.28, hdr_y + hdr_h / 2, title, color="#FFFFFF",
            fontsize=13.5, fontweight="bold", va="center", ha="left", zorder=4)
    ax.text(w - 0.28, hdr_y + hdr_h / 2, tag, color="#CBE7EE",
            fontsize=10.2, fontweight="bold", va="center", ha="right", zorder=4)
    return fig, ax


def rbox(ax, x, y, w, h, fc="#FFFFFF", ec="none", lw=1.4, r=0.10, ls="-", z=3, alpha=1.0):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.0,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls,
        zorder=z, alpha=alpha,
    )
    ax.add_patch(patch)
    return patch


def arrow(ax, x0, y0, x1, y1, color=PETROL_DARK, lw=2.0, scale=14, rad=0.0, z=5):
    ax.add_patch(FancyArrowPatch(
        (x0, y0), (x1, y1),
        arrowstyle="-|>", mutation_scale=scale, lw=lw, color=color,
        connectionstyle=f"arc3,rad={rad}", zorder=z,
    ))


def save_fig(fig, filename):
    path = os.path.join(OUT_DIR, filename)
    fig.savefig(path, dpi=300, transparent=True, bbox_inches="tight", pad_inches=0.03)
    plt.close(fig)
    print(f"[OK] Saved {path}")
    return path


# =========================================================================
# STAGE 1: REFERENCE GENOMES
# =========================================================================
def build_stage1():
    w, h = 6.4, 4.4
    fig, ax = new_card(w, h, "1. REFERENCE GENOMES", "1000G 30× GRCh38")

    # Main dataset headline
    ax.text(w / 2, 3.42, "992 Unrelated Reference Genomes",
            ha="center", va="center", fontsize=15.5, fontweight="bold", color=SLATE_DARK, zorder=4)

    # SAS Strata Header & 5 Cohort Blocks
    ax.text(0.30, 3.04, "489 South Asian (SAS) — Five Reference Cohorts",
            ha="left", va="center", fontsize=11.5, fontweight="bold", color=PETROL_DARK, zorder=4)

    cohorts = [
        ("GIH", "Gujarati"),
        ("ITU", "Telugu"),
        ("PJL", "Punjabi"),
        ("BEB", "Bengali"),
        ("STU", "Tamil"),
    ]
    tile_w, gap = 1.08, 0.10
    start_x = 0.30
    for i, (code, name) in enumerate(cohorts):
        tx = start_x + i * (tile_w + gap)
        rbox(ax, tx, 2.10, tile_w, 0.78, fc=PETROL_MID, ec=PETROL_DARK, lw=1.4, r=0.10, z=3)
        ax.text(tx + tile_w / 2, 2.60, code, ha="center", va="center",
                fontsize=14.5, fontweight="bold", color="#FFFFFF", zorder=4)
        ax.text(tx + tile_w / 2, 2.30, name, ha="center", va="center",
                fontsize=9.8, fontweight="bold", color="#D8F0F4", zorder=4)

    # EUR Strata Header & Block
    ax.text(0.30, 1.74, "503 European (EUR) — Comparator Reference Superpopulation",
            ha="left", va="center", fontsize=11.5, fontweight="bold", color=SLATE_MID, zorder=4)

    rbox(ax, 0.30, 0.96, 5.80, 0.62, fc=SLATE_MID, ec=SLATE_DARK, lw=1.2, r=0.10, z=3)
    ax.text(w / 2, 1.27, "503 European (EUR) Genomes",
            ha="center", va="center", fontsize=14.5, fontweight="bold", color="#FFFFFF", zorder=4)

    # Reference-genome boundary pill
    rbox(ax, 0.30, 0.24, 5.80, 0.48, fc=MIST_BG, ec=MIST_BORDER, lw=1.2, r=0.09, z=3)
    ax.text(w / 2, 0.48, "High-coverage GRCh38 reference cohorts (non-clinical genomes)",
            ha="center", va="center", fontsize=10.2, fontweight="bold", color=PETROL_DARK, zorder=4)

    return save_fig(fig, "stage1_reference_genomes.png")


# =========================================================================
# STAGE 2: GENETIC ANNOTATION & ACCESSIBILITY-MASK QC
# =========================================================================
def build_stage2():
    w, h = 7.2, 4.7
    fig, ax = new_card(w, h, "2. ANNOTATION & MASK QC", "PharmCAT v3.4.0 · CPIC 2022")

    # Top Section: Three Gene Locus Tracks -> Drug Associations
    genes = [
        (r"$\it{CYP2C19}$", "Clopidogrel",  3.68, [0.10, 0.22, 0.38, 0.56, 0.68, 0.85], [0.06, 0.05, 0.07, 0.05, 0.08, 0.09]),
        (r"$\it{SLCO1B1}$", "Statins",      3.22, [0.06, 0.18, 0.30, 0.44, 0.55, 0.72, 0.86], [0.05, 0.07, 0.05, 0.08, 0.05, 0.07, 0.08]),
        (r"$\it{ABCG2}$",   "Rosuvastatin", 2.76, [0.08, 0.19, 0.34, 0.49, 0.64, 0.82], [0.06, 0.06, 0.09, 0.06, 0.08, 0.10]),
    ]
    tx0, tx1 = 1.62, 4.64
    tlen = tx1 - tx0

    for g_lbl, d_lbl, yy, ex_pos, ex_w in genes:
        ax.text(0.32, yy, g_lbl, ha="left", va="center",
                fontsize=13.5, fontweight="bold", color=PETROL_DARK, zorder=4)
        # Intron backbone
        ax.plot([tx0, tx1], [yy, yy], color=PETROL_DARK, lw=2.0, zorder=3)
        # Exon bars
        for ep, ew in zip(ex_pos, ex_w):
            ax.add_patch(Rectangle(
                (tx0 + ep * tlen, yy - 0.095), ew * tlen, 0.19,
                fc=PETROL_DARK, ec="none", zorder=4
            ))
        arrow(ax, tx1 + 0.10, yy, 5.14, yy, color=PETROL_MID, lw=2.0, scale=13)
        rbox(ax, 5.20, yy - 0.16, 1.68, 0.32, fc=MIST_BG, ec=MIST_BORDER, lw=1.3, r=0.08, z=3)
        ax.text(6.04, yy, d_lbl, ha="center", va="center",
                fontsize=11.0, fontweight="bold", color=SLATE_DARK, zorder=4)

    # Horizontal divider
    ax.plot([0.28, w - 0.28], [2.42, 2.42], color=SLATE_LINE, lw=1.4, ls="--", zorder=2)

    # Bottom-Left: GRCh38 Strict Mask Decision Gate
    ax.text(0.30, 2.16, "GRCh38 Strict Accessibility Mask Audit",
            ha="left", va="center", fontsize=11.5, fontweight="bold", color=PETROL_DARK, zorder=4)

    # Input: 34 missing core sites
    rbox(ax, 0.30, 0.56, 1.14, 1.24, fc=SLATE_SOFT, ec=SLATE_MID, lw=1.5, r=0.10, z=3)
    ax.text(0.87, 1.38, "34", ha="center", va="center",
            fontsize=24, fontweight="bold", color=SLATE_DARK, zorder=4)
    ax.text(0.87, 0.88, "missing\ncore sites", ha="center", va="center",
            fontsize=9.6, fontweight="bold", color=SLATE_MUTED, linespacing=1.2, zorder=4)

    arrow(ax, 1.46, 1.18, 1.76, 1.18, color=SLATE_DARK, lw=2.0, scale=13)

    # Vertical Filter Gate
    rbox(ax, 1.80, 0.34, 0.32, 1.62, fc=PETROL_DARK, ec=PETROL_DARK, lw=0, r=0.09, z=4)
    ax.text(1.96, 1.15, "STRICT MASK", ha="center", va="center", rotation=90,
            fontsize=9.2, fontweight="bold", color="#FFFFFF", zorder=5)

    # Top Branch: 30 accessible -> 0|0
    arrow(ax, 2.12, 1.44, 2.46, 1.56, color=PETROL_MID, lw=2.2, scale=13, rad=-0.12)
    rbox(ax, 2.50, 1.22, 1.84, 0.72, fc=MIST_BG, ec=PETROL_MID, lw=1.6, r=0.10, z=3)
    ax.text(3.42, 1.69, "30 accessible → 0|0", ha="center", va="center",
            fontsize=10.6, fontweight="bold", color=PETROL_DARK, zorder=4)
    ax.text(3.42, 1.41, "Verified reference-fill", ha="center", va="center",
            fontsize=9.0, fontweight="bold", color=SLATE_MUTED, zorder=4)

    # Bottom Branch: 4 inaccessible -> ./.
    arrow(ax, 2.12, 0.90, 2.46, 0.78, color=OCHRE_MAIN, lw=2.2, scale=13, rad=0.12)
    rbox(ax, 2.50, 0.36, 1.84, 0.72, fc=OCHRE_SOFT, ec=OCHRE_EDGE, lw=1.6, r=0.10, z=3)
    ax.text(3.42, 0.83, "4 inaccessible → ./.", ha="center", va="center",
            fontsize=10.6, fontweight="bold", color="#8F5108", zorder=4)
    ax.text(3.42, 0.55, r"$\it{CYP2C19}$ kept missing", ha="center", va="center",
            fontsize=9.0, fontweight="bold", color=SLATE_MUTED, zorder=4)

    # Vertical divider
    ax.plot([4.54, 4.54], [0.32, 2.26], color=SLATE_LINE, lw=1.4, zorder=2)

    # Bottom-Right: Unambiguous SLCO1B1 Calling (32.9% -> 98.2%)
    ax.text(5.82, 2.16, r"Unambiguous $\it{SLCO1B1}$",
            ha="center", va="center", fontsize=11.5, fontweight="bold", color=PETROL_DARK, zorder=4)

    base_y = 0.68
    max_h = 1.24
    ax.plot([4.78, 6.86], [base_y, base_y], color=SLATE_MID, lw=1.4, zorder=3)

    # Variant-only bar (32.9%)
    h1 = max_h * 0.329
    rbox(ax, 4.98, base_y, 0.68, h1, fc=SLATE_MID, ec="none", r=0.06, z=3)
    ax.text(5.32, base_y + h1 + 0.13, "32.9%", ha="center", va="center",
            fontsize=12.0, fontweight="bold", color=SLATE_MID, zorder=4)
    ax.text(5.32, 0.42, "Variant-\nonly", ha="center", va="center",
            fontsize=9.5, fontweight="bold", color=SLATE_MUTED, linespacing=1.15, zorder=4)

    # Mask-verified bar (98.2%)
    h2 = max_h * 0.982
    rbox(ax, 5.98, base_y, 0.68, h2, fc=PETROL_MID, ec="none", r=0.06, z=3)
    ax.text(6.32, base_y + h2 - 0.18, "98.2%", ha="center", va="center",
            fontsize=12.0, fontweight="bold", color="#FFFFFF", zorder=4)
    ax.text(6.32, 0.42, "Mask-\nverified", ha="center", va="center",
            fontsize=9.5, fontweight="bold", color=PETROL_DARK, linespacing=1.15, zorder=4)

    # Curved upward gain arrow
    arrow(ax, 5.42, base_y + h1 + 0.30, 5.94, base_y + h2 - 0.14,
          color=PETROL_DARK, lw=2.0, scale=13, rad=-0.22)

    return save_fig(fig, "stage2_annotation_mask_qc.png")


# =========================================================================
# STAGE 3: DOSE-SPECIFIC DUAL ALERTS
# =========================================================================
def build_stage3():
    w, h = 6.4, 4.4
    fig, ax = new_card(w, h, "3. DOSE-SPECIFIC DUAL ALERTS", "2022 CPIC Criteria")

    # Top drug-combination strips
    rbox(ax, 0.28, 3.22, 3.04, 0.36, fc=OCHRE_SOFT, ec=OCHRE_EDGE, lw=1.4, r=0.08, z=3)
    ax.text(1.80, 3.40, "Clopidogrel + Atorvastatin (40 vs 80 mg)",
            ha="center", va="center", fontsize=8.8, fontweight="bold", color="#8F5108", zorder=4)

    rbox(ax, 3.44, 3.22, 2.68, 0.36, fc=SLATE_SOFT, ec=SLATE_LINE, lw=1.4, r=0.08, z=3)
    ax.text(4.78, 3.40, "Clopidogrel + Rosuvastatin (20 vs 40 mg)",
            ha="center", va="center", fontsize=8.6, fontweight="bold", color=SLATE_DARK, zorder=4)

    # Middle Hero Visual: Rising Dose Escalation Slope
    base_y = 1.72
    x0, y0 = 1.56, 1.84
    x1, y1 = 4.80, 2.88

    ax.plot([1.26, 5.10], [base_y, base_y], color=SLATE_LINE, lw=1.6, zorder=2)
    ax.add_patch(Polygon(
        [(x0, base_y), (x0, y0), (x1, y1), (x1, base_y)],
        closed=True, fc=OCHRE_MAIN, alpha=0.12, ec="none", zorder=2
    ))
    ax.plot([x0, x1], [y0, y1], color=OCHRE_MAIN, lw=4.6, solid_capstyle="round", zorder=4)

    # 40 mg endpoint
    ax.add_patch(Circle((x0, y0), 0.11, fc=SLATE_MID, ec="#FFFFFF", lw=2.2, zorder=5))
    ax.text(x0 - 0.20, y0 + 0.04, "0.46%", ha="right", va="center",
            fontsize=17.0, fontweight="bold", color=SLATE_DARK, zorder=5)
    rbox(ax, x0 - 0.44, 1.36, 0.88, 0.28, fc=SLATE_SOFT, ec=SLATE_LINE, lw=1.2, r=0.07, z=3)
    ax.text(x0, 1.50, "40 mg", ha="center", va="center",
            fontsize=10.5, fontweight="bold", color=SLATE_DARK, zorder=4)

    # 80 mg endpoint
    ax.add_patch(Circle((x1, y1), 0.19, fc=OCHRE_MAIN, alpha=0.18, ec="none", zorder=4))
    ax.add_patch(Circle((x1, y1), 0.12, fc=OCHRE_MAIN, ec="#FFFFFF", lw=2.2, zorder=5))
    ax.text(x1 + 0.22, y1 + 0.02, "4.87%", ha="left", va="center",
            fontsize=18.5, fontweight="bold", color=OCHRE_MAIN, zorder=5)
    rbox(ax, x1 - 0.44, 1.36, 0.88, 0.28, fc=OCHRE_SOFT, ec=OCHRE_EDGE, lw=1.3, r=0.07, z=3)
    ax.text(x1, 1.50, "80 mg", ha="center", va="center",
            fontsize=10.5, fontweight="bold", color="#8F5108", zorder=4)

    # Prominent 10.5x callout placed completely clear above left-middle slope
    rbox(ax, 0.34, 2.38, 2.52, 0.72, fc=OCHRE_SOFT, ec=OCHRE_EDGE, lw=1.6, r=0.10, z=4)
    ax.text(1.60, 2.86, "10.5× increase", ha="center", va="center",
            fontsize=17.0, fontweight="bold", color=OCHRE_MAIN, zorder=5)
    ax.text(1.60, 2.54, r"Dual alerts ($p = 5.38 \times 10^{-5}$)", ha="center", va="center",
            fontsize=9.3, fontweight="bold", color=SLATE_DARK, zorder=5)
    arrow(ax, 2.88, 2.66, 3.24, 2.46, color=OCHRE_MAIN, lw=1.8, scale=12)

    # Divider
    ax.plot([0.28, w - 0.28], [1.22, 1.22], color=SLATE_LINE, lw=1.4, ls="--", zorder=2)

    # Bottom Cohort Comparison (Telugu 7.87% vs Gujarati 0.00%)
    ax.text(0.32, 0.80, "80 mg SAS\nContrast", ha="left", va="center",
            fontsize=10.8, fontweight="bold", color=PETROL_DARK, linespacing=1.2, zorder=4)

    # Telugu (solid warm ochre circle)
    ax.add_patch(Circle((2.05, 0.80), 0.16, fc=OCHRE_MAIN, ec="#FFFFFF", lw=1.8, zorder=4))
    ax.text(2.34, 0.92, "Telugu (ITU)", ha="left", va="center",
            fontsize=11.0, fontweight="bold", color=SLATE_DARK, zorder=4)
    ax.text(2.34, 0.65, "7.87%", ha="left", va="center",
            fontsize=17.0, fontweight="bold", color=OCHRE_MAIN, zorder=4)

    # Gujarati (hollow slate ring — visibly zero)
    ax.add_patch(Circle((4.20, 0.80), 0.16, fc="#FFFFFF", ec=SLATE_MID, lw=2.6, zorder=4))
    ax.text(4.49, 0.92, "Gujarati (GIH)", ha="left", va="center",
            fontsize=11.0, fontweight="bold", color=SLATE_DARK, zorder=4)
    ax.text(4.49, 0.65, "0.00%", ha="left", va="center",
            fontsize=17.0, fontweight="bold", color=SLATE_MID, zorder=4)

    # Scientific accuracy footnote
    ax.text(w / 2, 0.26, "Reference-cohort classification (p = 0.0139); not clinical adverse-event risk",
            ha="center", va="center", fontsize=8.8, style="italic", color=SLATE_MUTED, zorder=4)

    return save_fig(fig, "stage3_dose_specific_alerts.png")


# =========================================================================
# STAGE 4: MARKER PANEL REDUCTION & VALIDATION
# =========================================================================
def build_stage4():
    w, h = 6.4, 4.4
    fig, ax = new_card(w, h, "4. MARKER PANEL REDUCTION", "Computational Benchmark")

    # Top Selection & Validation Pipeline
    rbox(ax, 0.28, 2.90, 1.72, 0.64, fc=MIST_BG, ec=MIST_BORDER, lw=1.4, r=0.10, z=3)
    ax.text(1.14, 3.22, "17 Polymorphic\nSAS Sites", ha="center", va="center",
            fontsize=10.5, fontweight="bold", color=PETROL_DARK, linespacing=1.22, zorder=4)

    arrow(ax, 2.02, 3.22, 2.28, 3.22, color=PETROL_DARK, lw=2.0, scale=13)

    rbox(ax, 2.30, 2.90, 1.92, 0.64, fc="#FFFFFF", ec=PETROL_MID, lw=1.5, r=0.10, z=3)
    ax.text(3.26, 3.22, "Greedy Max–Min\nOptimization", ha="center", va="center",
            fontsize=10.5, fontweight="bold", color=SLATE_DARK, linespacing=1.22, zorder=4)

    arrow(ax, 4.24, 3.22, 4.50, 3.22, color=PETROL_DARK, lw=2.0, scale=13)

    rbox(ax, 4.52, 2.90, 1.60, 0.64, fc=PETROL_DARK, ec=PETROL_DARK, lw=0, r=0.10, z=3)
    ax.text(5.32, 3.22, "5-Fold LOCO\nValidation", ha="center", va="center",
            fontsize=10.5, fontweight="bold", color="#FFFFFF", linespacing=1.22, zorder=4)

    # Divider
    ax.plot([0.28, w - 0.28], [2.66, 2.66], color=SLATE_LINE, lw=1.4, ls="--", zorder=2)

    # Left: 5-Marker Comparator Strip
    ax.text(1.48, 2.34, "5-Marker Comparator", ha="center", va="center",
            fontsize=12.2, fontweight="bold", color=SLATE_MID, zorder=4)

    sq_w, sq_h, sq_g = 0.40, 0.46, 0.08
    for i in range(5):
        rbox(ax, 0.32 + i * (sq_w + sq_g), 1.66, sq_w, sq_h,
             fc=SLATE_MID, ec=SLATE_DARK, lw=1.2, r=0.07, z=3)

    ax.text(1.48, 1.18, "80.98%", ha="center", va="center",
            fontsize=24.0, fontweight="bold", color=SLATE_DARK, zorder=4)

    # Center Arrow & Delta Pill
    arrow(ax, 2.76, 1.89, 3.64, 1.89, color=PETROL_MID, lw=2.6, scale=15)
    rbox(ax, 2.78, 1.00, 0.84, 0.56, fc=MIST_BG, ec=MIST_BORDER, lw=1.4, r=0.09, z=3)
    ax.text(3.20, 1.38, "−1 Marker", ha="center", va="center",
            fontsize=8.6, fontweight="bold", color=SLATE_MUTED, zorder=4)
    ax.text(3.20, 1.14, "−0.07 pp", ha="center", va="center",
            fontsize=10.2, fontweight="bold", color=PETROL_DARK, zorder=4)

    # Right: 4-Marker Panel Strip (4 teal + 1 dashed empty slot)
    ax.text(4.92, 2.34, "4-Marker Panel", ha="center", va="center",
            fontsize=12.2, fontweight="bold", color=PETROL_DARK, zorder=4)

    for i in range(5):
        sx = 3.76 + i * (sq_w + sq_g)
        if i < 4:
            rbox(ax, sx, 1.66, sq_w, sq_h, fc=PETROL_MID, ec=PETROL_DARK, lw=1.3, r=0.07, z=3)
        else:
            rbox(ax, sx, 1.66, sq_w, sq_h, fc="#FFFFFF", ec=SLATE_MUTED, lw=1.6, ls="--", r=0.07, z=3)
            ax.text(sx + sq_w / 2, 1.89, "−", ha="center", va="center",
                    fontsize=14, fontweight="bold", color=SLATE_MUTED, zorder=4)

    ax.text(4.92, 1.18, "80.91%", ha="center", va="center",
            fontsize=24.0, fontweight="bold", color=PETROL_MID, zorder=4)

    # Bottom Scientific Boundary Bar
    rbox(ax, 0.28, 0.24, 5.84, 0.46, fc=SLATE_SOFT, ec=SLATE_LINE, lw=1.2, r=0.09, z=3)
    ax.text(w / 2, 0.47, "Computational actionability concordance (not clinical validation)",
            ha="center", va="center", fontsize=10.0, fontweight="bold", color=SLATE_MUTED, zorder=4)

    return save_fig(fig, "stage4_panel_reduction.png")


# =========================================================================
# STAGE 5: PHASE SENSITIVITY & REMAINING CATALOG GAPS
# =========================================================================
def draw_chromatid(ax, x, y, w, h, fc="#E2E8F0", ec=PETROL_DARK):
    """Draws a crisp two-arm chromatid with a clean centromere constriction."""
    cent = y + h * 0.52
    rbox(ax, x, cent + 0.02, w, y + h - cent - 0.02, fc=fc, ec=ec, lw=1.5, r=w * 0.45, z=3)
    rbox(ax, x, y, w, cent - y - 0.02, fc=fc, ec=ec, lw=1.5, r=w * 0.45, z=3)


def build_stage5():
    w, h = 6.8, 4.4
    fig, ax = new_card(w, h, "5. PHASE SENSITIVITY & CATALOG GAPS", "SAS vs. EUR Evaluation")

    # Vertical split between Phase Sensitivity (left) and Catalog Gaps (right)
    ax.plot([3.68, 3.68], [0.68, 3.54], color=SLATE_LINE, lw=1.5, zorder=2)

    # --- LEFT HALF: PHASE SENSITIVITY ---
    ax.text(1.94, 3.42, "Haplotype Phase Removal", ha="center", va="center",
            fontsize=11.8, fontweight="bold", color=PETROL_DARK, zorder=4)

    # Phased chromosome pair
    cy, ch, cw = 2.26, 0.94, 0.24
    draw_chromatid(ax, 0.56, cy, cw, ch)
    draw_chromatid(ax, 0.90, cy, cw, ch)
    # Fixed allele bands (ochre on left chromatid, petrol on right chromatid)
    ax.add_patch(Rectangle((0.57, cy + 0.68), cw - 0.02, 0.09, fc=OCHRE_MAIN, ec="none", zorder=4))
    ax.add_patch(Rectangle((0.91, cy + 0.20), cw - 0.02, 0.09, fc=PETROL_MID, ec="none", zorder=4))
    ax.text(0.85, 2.02, "Phased (|)", ha="center", va="center",
            fontsize=10.2, fontweight="bold", color=SLATE_DARK, zorder=4)

    arrow(ax, 1.32, cy + ch / 2, 1.88, cy + ch / 2, color=PETROL_DARK, lw=2.2, scale=14)

    # Unphased chromosome pair (unlinked allele positions spanning both copies)
    draw_chromatid(ax, 2.06, cy, cw, ch)
    draw_chromatid(ax, 2.40, cy, cw, ch)
    ax.plot([2.02, 2.68], [cy + 0.72, cy + 0.72], color=OCHRE_MAIN, lw=3.0, ls="--", zorder=5)
    ax.plot([2.02, 2.68], [cy + 0.24, cy + 0.24], color=PETROL_MID, lw=3.0, ls="--", zorder=5)
    ax.text(2.35, 2.02, "Unphased (/)", ha="center", va="center",
            fontsize=10.2, fontweight="bold", color=SLATE_DARK, zorder=4)

    # Phenotype Shift Metric Tiles
    ax.text(1.94, 1.66, "Phenotype Shift Rate", ha="center", va="center",
            fontsize=10.8, fontweight="bold", color=SLATE_DARK, zorder=4)

    rbox(ax, 0.30, 0.78, 1.54, 0.72, fc=MIST_BG, ec=PETROL_MID, lw=1.6, r=0.10, z=3)
    ax.text(1.07, 1.32, "SAS", ha="center", va="center",
            fontsize=10.5, fontweight="bold", color=PETROL_DARK, zorder=4)
    ax.text(1.07, 1.00, "0.00%", ha="center", va="center",
            fontsize=19.5, fontweight="bold", color=PETROL_MID, zorder=4)

    rbox(ax, 1.98, 0.78, 1.54, 0.72, fc=SLATE_SOFT, ec=SLATE_MID, lw=1.5, r=0.10, z=3)
    ax.text(2.75, 1.32, "EUR", ha="center", va="center",
            fontsize=10.5, fontweight="bold", color=SLATE_MID, zorder=4)
    ax.text(2.75, 1.00, "1.59%", ha="center", va="center",
            fontsize=19.5, fontweight="bold", color=SLATE_DARK, zorder=4)

    # --- RIGHT HALF: UNCALLED GENE EVALUATIONS (DUMBBELL) ---
    ax.text(5.22, 3.42, "Uncalled Gene Evaluations", ha="center", va="center",
            fontsize=11.8, fontweight="bold", color=PETROL_DARK, zorder=4)

    # Dumbbell axis anchored to 0% -> 22%
    ax0, ax1, ay = 3.98, 6.46, 2.66
    span = ax1 - ax0
    x_eur = ax0 + (9.28 / 22.0) * span
    x_sas = ax0 + (18.81 / 22.0) * span

    # Light zero-anchored scale track
    ax.plot([ax0, ax1], [ay, ay], color=SLATE_LINE, lw=2.2, solid_capstyle="round", zorder=2)
    ax.plot([ax0, ax0], [ay - 0.10, ay + 0.10], color=SLATE_MUTED, lw=1.6, zorder=3)
    ax.text(ax0, ay - 0.25, "0%", ha="center", va="center",
            fontsize=9.0, fontweight="bold", color=SLATE_MUTED, zorder=4)

    # Dumbbell connector & ~2x pill
    ax.plot([x_eur, x_sas], [ay, ay], color=SLATE_MID, lw=4.0, zorder=3)
    rbox(ax, (x_eur + x_sas) / 2 - 0.30, ay + 0.20, 0.60, 0.28,
         fc=OCHRE_SOFT, ec=OCHRE_EDGE, lw=1.2, r=0.07, z=4)
    ax.text((x_eur + x_sas) / 2, ay + 0.34, "~2×", ha="center", va="center",
            fontsize=10.5, fontweight="bold", color=OCHRE_MAIN, zorder=5)

    # EUR & SAS endpoints
    ax.add_patch(Circle((x_eur, ay), 0.13, fc=SLATE_MID, ec="#FFFFFF", lw=2.0, zorder=5))
    ax.text(x_eur, 2.18, "EUR\n9.28%", ha="center", va="center",
            fontsize=12.5, fontweight="bold", color=SLATE_MID, linespacing=1.18, zorder=4)

    ax.add_patch(Circle((x_sas, ay), 0.15, fc=OCHRE_MAIN, ec="#FFFFFF", lw=2.0, zorder=5))
    ax.text(x_sas, 2.18, "SAS\n18.81%", ha="center", va="center",
            fontsize=13.0, fontweight="bold", color=OCHRE_MAIN, linespacing=1.18, zorder=4)

    # Clear explanatory distinction box
    rbox(ax, 3.92, 0.78, 2.58, 0.88, fc=OCHRE_SOFT, ec=OCHRE_EDGE, lw=1.4, r=0.10, z=3)
    ax.text(5.21, 1.38, "Gene-level evaluations\n(not individuals)", ha="center", va="center",
            fontsize=10.0, fontweight="bold", color=SLATE_DARK, linespacing=1.2, zorder=4)
    ax.text(5.21, 0.96, r"Unassigned alleles ($\it{CYP2C19}$ *40; $\it{SLCO1B1}$ *54)",
            ha="center", va="center", fontsize=8.0, fontweight="bold", color="#8F5108", zorder=4)

    # Footer boundary line
    ax.text(w / 2, 0.32, "Computational reference-genome evaluation; not clinical prescribing guidance.",
            ha="center", va="center", fontsize=9.2, style="italic", color=SLATE_MUTED, zorder=4)

    return save_fig(fig, "stage5_phase_and_gaps.png")


# =========================================================================
# CONTACT SHEET PREVIEW OF ALL 5 INDIVIDUAL STAGES
# =========================================================================
def build_preview(paths):
    fig, axes = plt.subplots(2, 3, figsize=(15.0, 7.2), dpi=200)
    fig.patch.set_facecolor("#EEF6F8")
    axes_flat = axes.flatten()
    for ax, p in zip(axes_flat[:5], paths):
        ax.imshow(mpimg.imread(p))
        ax.set_title(os.path.basename(p), fontsize=10, fontweight="bold", color=PETROL_DARK, pad=6)
        ax.axis("off")
    axes_flat[5].axis("off")
    axes_flat[5].text(
        0.5, 0.5,
        "5 Independent 300-DPI PNGs\n\nDrag each file into Canva\nand resize freely without\nfont overlap or distortion.",
        ha="center", va="center", fontsize=12, fontweight="bold", color=PETROL_DARK,
        bbox=dict(boxstyle="round,pad=0.8", fc="#FFFFFF", ec=MIST_BORDER, lw=1.8)
    )
    plt.tight_layout(pad=1.2)
    out = os.path.join(OUT_DIR, "all_stages_preview.png")
    fig.savefig(out, dpi=200)
    plt.close(fig)
    print(f"[OK] Saved Contact Sheet Preview -> {out}")


if __name__ == "__main__":
    out_paths = [
        build_stage1(),
        build_stage2(),
        build_stage3(),
        build_stage4(),
        build_stage5(),
    ]
    build_preview(out_paths)
