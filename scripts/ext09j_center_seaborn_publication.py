#!/usr/bin/env python3
"""
scripts/ext09j_center_seaborn_publication.py
Publication-grade Matplotlib + Seaborn figures for the Center Column of the
1m x 1m Aavishkar poster, color-harmonized to a Petrol-Teal / Mist-Teal palette
with warm Ochre discovery accents (zero harsh red).

Outputs (all 300 DPI, locked fonts, ready for Canva):
  - fig1_dose_escalation.png      (10.0 x 3.4 in)
  - fig2_cohort_forest.png        (10.0 x 3.7 in)
  - fig3_panel_parity.png         (10.0 x 3.2 in)
  - fig4_mask_and_qr_row.png      (10.0 x 3.6 in — flush 70/30 row, zero gap)
  - fig4_mask_only.png            (7.0 x 3.6 in)
  - fig5_qr_only.png              (3.0 x 3.6 in)
"""

import os
import argparse
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
from matplotlib.gridspec import GridSpec
import seaborn as sns
import qrcode

OUT_DIR = "results/extension/poster_assets/center_seaborn_pub"
os.makedirs(OUT_DIR, exist_ok=True)

# -------------------------------------------------------------------------
# HARMONIZED BIOMEDICAL PALETTE (Matched to Petrol-Teal Canva Poster)
# -------------------------------------------------------------------------
PETROL_DARK  = "#1B4F5C"   # Primary anchor (matches Canva banner)
PETROL_MID   = "#2B7A8C"   # Active discovery / verified teal
MIST_BG      = "#EEF6F8"   # Ultra-light card tint
MIST_BORDER  = "#9ECAD3"   # Card border matching Canva boxes
OCHRE_MAIN   = "#C87A19"   # Warm insight/escalation accent (no "danger" red)
OCHRE_SOFT   = "#FDF4E7"   # Soft warm callout fill
OCHRE_EDGE   = "#E5B472"
SLATE_DARK   = "#334155"   # Primary ink
SLATE_MID    = "#64748B"   # Secondary ink / neutral comparator
SLATE_LIGHT  = "#CBD5E1"   # Subtle gridlines

sns.set_theme(style="white")
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "axes.edgecolor": SLATE_LIGHT,
    "axes.linewidth": 1.2,
    "text.color": SLATE_DARK,
    "axes.labelcolor": SLATE_DARK,
    "xtick.color": SLATE_DARK,
    "ytick.color": SLATE_DARK,
})

def wilson_ci(k, n, z=1.959963984540054):
    p = k / n
    denom = 1.0 + z**2 / n
    center = (p + z**2 / (2.0 * n)) / denom
    half = (z * np.sqrt((p * (1.0 - p) + z**2 / (4.0 * n)) / n)) / denom
    return 100.0 * p, 100.0 * max(0.0, center - half), 100.0 * min(1.0, center + half)

def add_panel_frame(fig, title, subtitle):
    """Adds a crisp petrol-teal top header bar & mist border to a figure."""
    bg_ax = fig.add_axes([0, 0, 1, 1], zorder=-10)
    bg_ax.set_xlim(0, 1)
    bg_ax.set_ylim(0, 1)
    bg_ax.axis("off")

    # Outer card border
    bg_ax.add_patch(FancyBboxPatch(
        (0.008, 0.015), 0.984, 0.970,
        boxstyle="round,pad=0.004,rounding_size=0.025",
        facecolor="#FFFFFF", edgecolor=MIST_BORDER, linewidth=2.2
    ))
    # Header strip
    bg_ax.add_patch(FancyBboxPatch(
        (0.008, 0.845), 0.984, 0.140,
        boxstyle="round,pad=0.004,rounding_size=0.020",
        facecolor=PETROL_DARK, edgecolor=PETROL_DARK, linewidth=0
    ))
    bg_ax.text(0.028, 0.915, title, color="#FFFFFF", fontsize=14.5,
               fontweight="bold", va="center", ha="left")
    bg_ax.text(0.972, 0.915, subtitle, color="#CBE7EE", fontsize=11.0,
               fontweight="bold", va="center", ha="right")

# =========================================================================
# FIGURE 1: DOSE ESCALATION SLOPE + 95% WILSON CI (WITH COHORT TRAJECTORIES)
# =========================================================================
def make_fig1():
    fig = plt.figure(figsize=(10.0, 3.45), dpi=300)
    add_panel_frame(
        fig,
        "1. DOSE-STRATIFIED DUAL-ALERT ESCALATION",
        "Clopidogrel + Atorvastatin · SAS (N = 431)"
    )
    ax = fig.add_axes([0.11, 0.17, 0.84, 0.61])
    ax.set_facecolor("#FFFFFF")

    # Exact pooled SAS values + Wilson 95% CIs
    p40, lo40, hi40 = wilson_ci(2, 431)    # 0.46% [0.13, 1.68]
    p80, lo80, hi80 = wilson_ci(21, 431)   # 4.87% [3.21, 7.33]

    # Subtle background trajectories for the 5 individual SAS cohorts
    cohort_traj = [
        ("ITU", 1.12, 7.87),
        ("BEB", 0.00, 6.58),
        ("STU", 0.00, 5.49),
        ("PJL", 1.12, 4.49),
        ("GIH", 0.00, 0.00),
    ]
    for name, y0, y1 in cohort_traj:
        ax.plot([0, 1], [y0, y1], color=MIST_BORDER, lw=1.6, alpha=0.65, ls="--", zorder=2)
        ax.scatter([0, 1], [y0, y1], color=MIST_BORDER, s=26, alpha=0.8, zorder=2)

    # Shaded confidence band between endpoints (subtle warm ochre tint)
    ax.fill_between([0, 1], [lo40, lo80], [hi40, hi80], color=OCHRE_MAIN, alpha=0.10, zorder=3)

    # Bold primary SAS pooled slope line
    ax.plot([0, 1], [p40, p80], color=OCHRE_MAIN, lw=4.5, solid_capstyle="round", zorder=5)

    # Wilson 95% CI Error Bars
    ax.errorbar(0, p40, yerr=[[p40 - lo40], [hi40 - p40]], fmt="o",
                color=SLATE_MID, ecolor=SLATE_MID, elinewidth=2.4, capsize=7,
                markersize=12, markeredgecolor="#FFFFFF", markeredgewidth=2.2, zorder=6)
    ax.errorbar(1, p80, yerr=[[p80 - lo80], [hi80 - p80]], fmt="o",
                color=OCHRE_MAIN, ecolor=OCHRE_MAIN, elinewidth=2.6, capsize=7,
                markersize=14, markeredgecolor="#FFFFFF", markeredgewidth=2.4, zorder=6)

    # Endpoint Labels (clear white space on left & right)
    ax.text(-0.07, p40 + 0.5, f"{p40:.2f}%", ha="right", va="bottom",
            fontsize=20, fontweight="bold", color=SLATE_DARK)
    ax.text(-0.07, p40 - 0.1, "2 / 431\n(95% CI: 0.1–1.7%)", ha="right", va="top",
            fontsize=9.8, fontweight="bold", color=SLATE_MID)

    ax.text(1.07, p80 + 0.2, f"{p80:.2f}%", ha="left", va="bottom",
            fontsize=22, fontweight="bold", color=OCHRE_MAIN)
    ax.text(1.07, p80 - 0.4, "21 / 431\n(95% CI: 3.2–7.3%)", ha="left", va="top",
            fontsize=9.8, fontweight="bold", color=SLATE_DARK)

    # Central Callout Box (10.5x Jump)
    bbox_props = dict(boxstyle="round,pad=0.55", fc=OCHRE_SOFT, ec=OCHRE_EDGE, lw=1.8)
    ax.text(0.46, 6.25, "10.5× Alert Increase\nSame Genomes · Fisher p = 5.38 × 10⁻⁵",
            ha="center", va="center", fontsize=12.5, fontweight="bold",
            color="#8F5108", bbox=bbox_props, zorder=7)
    ax.annotate("", xy=(0.56, 3.15), xytext=(0.48, 4.95),
                arrowprops=dict(arrowstyle="-|>", color=OCHRE_MAIN, lw=2.0, connectionstyle="arc3,rad=0.15"),
                zorder=6)

    # Subtle Legend Note for dashed lines
    ax.text(0.98, 8.15, "Dashed lines = 5 individual SAS sub-cohorts",
            ha="right", va="top", fontsize=9.2, style="italic", color=SLATE_MID)

    ax.set_xlim(-0.34, 1.38)
    ax.set_ylim(-0.6, 8.8)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Atorvastatin 40 mg\n(Standard Dose)", "Atorvastatin 80 mg\n(High-Intensity Dose)"],
                       fontsize=12.5, fontweight="bold")
    ax.set_ylabel("Dual-Alert Rate (%)", fontsize=12, fontweight="bold")
    ax.yaxis.grid(True, linestyle=":", color=SLATE_LIGHT, lw=1.1)
    ax.set_axisbelow(True)
    sns.despine(ax=ax, top=True, right=True)

    out = os.path.join(OUT_DIR, "fig1_dose_escalation.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"[OK] {out}")

# =========================================================================
# FIGURE 2: UNPOOLED 5-COHORT FOREST / CLEVELAND DOT PLOT WITH 95% WILSON CI
# =========================================================================
def make_fig2():
    fig = plt.figure(figsize=(10.0, 3.70), dpi=300)
    add_panel_frame(
        fig,
        "2. UNPOOLED SOUTH ASIAN COHORT STRATIFICATION (80 mg)",
        "1000G Reference Cohorts · 95% Wilson CIs"
    )
    ax = fig.add_axes([0.21, 0.17, 0.74, 0.62])
    ax.set_facecolor("#FFFFFF")

    cohorts = [
        ("Telugu (ITU)",   7.87, 3.86, 15.36, "7/89", OCHRE_MAIN),
        ("Bengali (BEB)",  6.58, 2.84, 14.49, "5/76", PETROL_DARK),
        ("Tamil (STU)",    5.49, 2.37, 12.22, "5/91", PETROL_MID),
        ("Punjabi (PJL)",  4.49, 1.76, 10.99, "4/89", "#4B97A8"),
        ("Gujarati (GIH)", 0.00, 0.00,  4.28, "0/86", SLATE_MID),
    ]

    ys = np.arange(len(cohorts))[::-1]

    # Pooled SAS Reference Line (4.87%)
    ax.axvline(4.87, color=PETROL_DARK, ls="--", lw=2.0, alpha=0.85, zorder=2)
    ax.text(5.15, 4.35, "Pooled SAS Mean: 4.87%", fontsize=10.5, fontweight="bold",
            color=PETROL_DARK, va="center", ha="left",
            bbox=dict(boxstyle="round,pad=0.25", fc=MIST_BG, ec=MIST_BORDER, lw=1.0))

    # Horizontal CI whiskers + crisp dots
    for y, (label, est, lo, hi, frac, col) in zip(ys, cohorts):
        # Soft track line across row
        ax.axhline(y, color="#F1F5F9", lw=14, zorder=1)
        # 95% Wilson CI bar
        ax.plot([lo, hi], [y, y], color=col, lw=3.2, solid_capstyle="round", zorder=3)
        ax.plot([lo, lo], [y - 0.14, y + 0.14], color=col, lw=2.2, zorder=3)
        ax.plot([hi, hi], [y - 0.14, y + 0.14], color=col, lw=2.2, zorder=3)
        # Point estimate marker (hollow circle for 0.00% GIH!)
        if est == 0.0:
            ax.scatter(est, y, s=180, facecolor="#FFFFFF", edgecolor=SLATE_MID,
                       linewidth=2.8, zorder=5)
        else:
            ax.scatter(est, y, s=210, facecolor=col, edgecolor="#FFFFFF",
                       linewidth=2.2, zorder=5)
        # Right-side crisp value + fraction
        txt_col = OCHRE_MAIN if "ITU" in label else (SLATE_MID if est == 0.0 else SLATE_DARK)
        ax.text(hi + 0.45, y, f"{est:.2f}%  ({frac})", va="center", ha="left",
                fontsize=12.0, fontweight="bold", color=txt_col)

    # Significance callout box bottom-right
    ax.text(19.6, 0.22,
            "ITU vs. GIH Divergence\nFisher exact p = 0.0139\n(Pooling masks regional variance)",
            ha="right", va="bottom", fontsize=10.5, fontweight="bold", color=PETROL_DARK,
            bbox=dict(boxstyle="round,pad=0.45", fc=MIST_BG, ec=PETROL_MID, lw=1.4))

    ax.set_yticks(ys)
    ax.set_yticklabels([c[0] for c in cohorts], fontsize=12.5, fontweight="bold")
    ax.set_xlim(-0.8, 20.2)
    ax.set_ylim(-0.6, 4.75)
    ax.set_xlabel("Dual Clopidogrel + Atorvastatin (80 mg) Alert Rate (% ± 95% Wilson CI)",
                  fontsize=11.2, fontweight="bold")
    ax.xaxis.grid(True, linestyle=":", color=SLATE_LIGHT, lw=1.1)
    ax.set_axisbelow(True)
    sns.despine(ax=ax, top=True, right=True, left=True)
    ax.tick_params(axis="y", length=0)

    out = os.path.join(OUT_DIR, "fig2_cohort_forest.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"[OK] {out}")

# =========================================================================
# FIGURE 3: 4-MARKER vs 5-MARKER ACTIONABILITY PARITY (SEABORN GROUPED PLOT)
# =========================================================================
def make_fig3():
    fig = plt.figure(figsize=(10.0, 3.25), dpi=300)
    add_panel_frame(
        fig,
        "3. TARGETED PANEL COMPRESSION & CONCORDANCE PARITY",
        "Protocol 1 Assay Sim · Leak-Free 5-Fold LOCO (J = 0.87)"
    )
    ax = fig.add_axes([0.15, 0.25, 0.80, 0.52])
    ax.set_facecolor("#FFFFFF")

    groups = ["South Asian\n(SAS · 1,467 calls)", "European\n(EUR · 1,509 calls)"]
    y_pos = np.array([1.0, 0.0])
    h = 0.28

    vals_5 = [80.98, 90.39]
    vals_4 = [80.91, 90.19]
    deltas = ["−0.07 pp", "−0.20 pp"]

    # Clean Horizontal Paired Bars (Zero Clutter)
    ax.barh(y_pos + h/2 + 0.02, vals_5, height=h, color=SLATE_MID, alpha=0.82,
            edgecolor="none", label="5-Marker Comparator (AMP Tier 1 + Statin Proxies)")
    ax.barh(y_pos - h/2 - 0.02, vals_4, height=h, color=PETROL_MID,
            edgecolor="none", label="4-Marker Panel (Ours: 20% Fewer Markers)")

    for i, y in enumerate(y_pos):
        ax.text(vals_5[i] + 0.8, y + h/2 + 0.02, f"{vals_5[i]:.2f}%",
                va="center", ha="left", fontsize=12.5, fontweight="bold", color=SLATE_MID)
        ax.text(vals_4[i] + 0.8, y - h/2 - 0.02, f"{vals_4[i]:.2f}%",
                va="center", ha="left", fontsize=13.5, fontweight="bold", color=PETROL_DARK)
        # Compact parity pill beside pair
        ax.text(98.2, y, f"Δ {deltas[i]}\nParity", va="center", ha="center",
                fontsize=10.5, fontweight="bold", color=PETROL_DARK,
                bbox=dict(boxstyle="round,pad=0.32", fc=MIST_BG, ec=MIST_BORDER, lw=1.3))

    # Subtle 81.19% SAS callable ceiling line
    ax.axvline(81.19, color=OCHRE_MAIN, ls=":", lw=1.8, alpha=0.9)
    ax.text(80.6, 1.46, "SAS Catalog Ceiling (81.2%)", ha="right", va="bottom",
            fontsize=9.8, fontweight="bold", color=OCHRE_MAIN)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(groups, fontsize=12.0, fontweight="bold")
    ax.set_xlim(60, 103.5)
    ax.set_ylim(-0.48, 1.58)
    ax.set_xlabel("Actionability Concordance vs. Whole-Genome Baseline (%)",
                  fontsize=11.0, fontweight="bold")
    ax.xaxis.grid(True, linestyle=":", color=SLATE_LIGHT, lw=1.1)
    ax.set_axisbelow(True)
    sns.despine(ax=ax, top=True, right=True)

    # Legend placed cleanly below axis + 4-Marker Key strip
    ax.legend(loc="upper left", bbox_to_anchor=(0.0, 1.04), frameon=False,
              ncol=2, fontsize=10.0)
    fig.text(0.50, 0.045,
             "4-Marker Panel Key:  CYP2C19 *2, *3  ·  SLCO1B1 *5  ·  ABCG2 Q141K   |   Cross-Cohort Stability: 5-Fold LOCO Jaccard = 0.87",
             ha="center", va="center", fontsize=10.2, fontweight="bold", color=PETROL_DARK,
             bbox=dict(boxstyle="round,pad=0.35", fc=MIST_BG, ec=MIST_BORDER, lw=1.2))

    out = os.path.join(OUT_DIR, "fig3_panel_parity.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"[OK] {out}")

# =========================================================================
# FIGURE 4 + WORKING QR ROW (FLUSH 70% / 30% BOTTOM BAND — ZERO DEAD SPACE)
# =========================================================================
def build_qr_rgb(url):
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=14,
        border=4,   # ISO-compliant 4-module pure white quiet zone
    )
    qr.add_data(url)
    qr.make(fit=True)
    return np.array(qr.make_image(fill_color="black", back_color="white").convert("RGB"))

def make_fig4_and_qr(qr_url):
    qr_arr = build_qr_rgb(qr_url)

    # --- A. COMBINED FLUSH 70/30 ROW (ZERO WHITE GAP IN CANVA) ---
    fig = plt.figure(figsize=(10.0, 3.55), dpi=300)
    bg = fig.add_axes([0, 0, 1, 1], zorder=-10)
    bg.set_xlim(0, 1)
    bg.set_ylim(0, 1)
    bg.axis("off")

    # Left Card Frame (0.008 -> 0.692)
    bg.add_patch(FancyBboxPatch(
        (0.008, 0.018), 0.684, 0.964,
        boxstyle="round,pad=0.004,rounding_size=0.025",
        facecolor="#FFFFFF", edgecolor=MIST_BORDER, linewidth=2.2
    ))
    bg.add_patch(FancyBboxPatch(
        (0.008, 0.840), 0.684, 0.142,
        boxstyle="round,pad=0.004,rounding_size=0.020",
        facecolor=PETROL_DARK, edgecolor=PETROL_DARK, linewidth=0
    ))
    bg.text(0.028, 0.911, "4. ACCESSIBILITY-MASK AUDIT (SLCO1B1 RECOVERY)",
            color="#FFFFFF", fontsize=13.0, fontweight="bold", va="center")

    # Right QR Card Frame (0.710 -> 0.992) — EXACT SAME HEIGHT!
    bg.add_patch(FancyBboxPatch(
        (0.710, 0.018), 0.282, 0.964,
        boxstyle="round,pad=0.004,rounding_size=0.025",
        facecolor="#FFFFFF", edgecolor=MIST_BORDER, linewidth=2.2
    ))
    bg.add_patch(FancyBboxPatch(
        (0.710, 0.840), 0.282, 0.142,
        boxstyle="round,pad=0.004,rounding_size=0.020",
        facecolor=PETROL_MID, edgecolor=PETROL_MID, linewidth=0
    ))
    bg.text(0.851, 0.911, "INTERACTIVE DEMO & REFS",
            color="#FFFFFF", fontsize=11.5, fontweight="bold", va="center", ha="center")

    # Left Plot: SLCO1B1 Before/After Bar Chart (Matplotlib)
    ax = fig.add_axes([0.085, 0.22, 0.34, 0.54])
    ax.set_facecolor("#FFFFFF")
    bars = ax.bar([0, 1], [32.9, 98.2], width=0.52, color=[SLATE_MID, PETROL_MID], zorder=3)
    ax.text(0, 36.5, "32.9%", ha="center", va="bottom", fontsize=15.5, fontweight="bold", color=SLATE_MID)
    ax.text(1, 101.0, "98.2%", ha="center", va="bottom", fontsize=16.5, fontweight="bold", color=PETROL_DARK)
    # Curved upward arrow (+65.3 pp)
    ax.annotate("+65.3 pp", xy=(0.82, 92), xytext=(0.12, 74),
                ha="center", va="center", fontsize=11.5, fontweight="bold", color=PETROL_DARK,
                arrowprops=dict(arrowstyle="-|>", color=PETROL_DARK, lw=2.2, connectionstyle="arc3,rad=-0.2"),
                bbox=dict(boxstyle="round,pad=0.25", fc=MIST_BG, ec=MIST_BORDER, lw=1.2))
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Variant-Only\n(Mode 1)", "Mask-Verified\n(Mode 2)"], fontsize=11.0, fontweight="bold")
    ax.set_ylabel("Unambiguous Calls (%)", fontsize=10.5, fontweight="bold")
    ax.set_ylim(0, 118)
    ax.yaxis.grid(True, linestyle=":", color=SLATE_LIGHT, lw=1.0)
    ax.set_axisbelow(True)
    sns.despine(ax=ax, top=True, right=True)

    # Middle-Left QC Decision Breakdown (34 -> 30 | 4) — Crisp Vertical Summary
    bg.add_patch(FancyBboxPatch(
        (0.455, 0.59), 0.215, 0.19,
        boxstyle="round,pad=0.004,rounding_size=0.018",
        facecolor="#F1F5F9", edgecolor=SLATE_MID, linewidth=1.4
    ))
    bg.text(0.562, 0.715, "34 Missing Core Sites", ha="center", va="center",
            fontsize=11.0, fontweight="bold", color=SLATE_DARK)
    bg.text(0.562, 0.635, "Checked vs. GRCh38 Mask", ha="center", va="center",
            fontsize=9.2, fontweight="bold", color=SLATE_MID)

    # Two clean outcome tiles directly below
    bg.add_patch(FancyBboxPatch(
        (0.455, 0.34), 0.215, 0.20,
        boxstyle="round,pad=0.004,rounding_size=0.018",
        facecolor=MIST_BG, edgecolor=PETROL_MID, linewidth=1.6
    ))
    bg.text(0.475, 0.44, "30", ha="left", va="center", fontsize=22, fontweight="bold", color=PETROL_DARK)
    bg.text(0.535, 0.475, "Accessible → 0|0", ha="left", va="center", fontsize=10.2, fontweight="bold", color=PETROL_DARK)
    bg.text(0.535, 0.395, "Verified reference-fill", ha="left", va="center", fontsize=8.8, color=SLATE_MID)

    bg.add_patch(FancyBboxPatch(
        (0.455, 0.09), 0.215, 0.20,
        boxstyle="round,pad=0.004,rounding_size=0.018",
        facecolor=OCHRE_SOFT, edgecolor=OCHRE_EDGE, linewidth=1.6
    ))
    bg.text(0.479, 0.19, "4", ha="left", va="center", fontsize=22, fontweight="bold", color=OCHRE_MAIN)
    bg.text(0.535, 0.225, "Inaccessible → ./.", ha="left", va="center", fontsize=10.2, fontweight="bold", color="#8F5108")
    bg.text(0.535, 0.145, "Retained as no-call", ha="left", va="center", fontsize=8.8, color=SLATE_MID)

    # Right QR Panel (Exact Scannable Pure B&W Matrix with 4-module Quiet Zone)
    qax = fig.add_axes([0.742, 0.26, 0.218, 0.54])
    qax.imshow(qr_arr, interpolation="nearest")
    qax.axis("off")

    bg.text(0.851, 0.195, "Scan for 3D DNA Visualizer,", ha="center", va="center",
            fontsize=10.5, fontweight="bold", color=PETROL_DARK)
    bg.text(0.851, 0.125, "Full Citations [1–5] & Audit", ha="center", va="center",
            fontsize=10.0, fontweight="bold", color=SLATE_MID)
    bg.text(0.851, 0.060, "Anonymous · Offline-Ready", ha="center", va="center",
            fontsize=8.5, fontweight="bold", color=PETROL_MID)

    out_row = os.path.join(OUT_DIR, "fig4_mask_and_qr_row.png")
    fig.savefig(out_row, dpi=300)
    plt.close(fig)
    print(f"[OK] {out_row}")

    # --- B. STANDALONE HIGH-CONTRAST QR IMAGE (if needed separately) ---
    qfig = plt.figure(figsize=(3.2, 3.8), dpi=300)
    qfig.patch.set_facecolor("#FFFFFF")
    qa = qfig.add_axes([0.08, 0.22, 0.84, 0.72])
    qa.imshow(qr_arr, interpolation="nearest")
    qa.axis("off")
    qfig.text(0.5, 0.14, "Scan: 3D Demo & Full References [1–5]", ha="center",
              fontsize=9.5, fontweight="bold", color=PETROL_DARK)
    qfig.text(0.5, 0.06, qr_url.replace("https://", ""), ha="center",
              fontsize=7.5, color=SLATE_MID)
    out_qr = os.path.join(OUT_DIR, "fig5_qr_standalone.png")
    qfig.savefig(out_qr, dpi=300)
    plt.close(qfig)
    print(f"[OK] {out_qr}  (Encoded URL: {qr_url})")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--qr-url", default="https://example.com",
                        help="Your real live anonymous Netlify Drop / Cloudflare Pages URL")
    args = parser.parse_args()

    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4_and_qr(args.qr_url)

    # Open folder in Windows Explorer so all 4 PNGs are immediately ready for Canva
    print(f"\n[DONE] All 4 publication PNGs saved in: {OUT_DIR}")

if __name__ == "__main__":
    main()
