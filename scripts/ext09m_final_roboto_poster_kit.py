#!/usr/bin/env python3
"""
scripts/ext09m_final_roboto_poster_kit.py
Generates the 3 final flat-color, zero-legend, zero-duplication poster graphics
in authentic Roboto typography (headings >=23-24 pt Bold, essential labels 18-20 pt,
axis numbers 14-15 pt) with an offline browser exporter for 300-DPI PNGs & SVGs.
"""

import os
import re
import base64
import urllib.request
import numpy as np

OUT_DIR = "results/extension/poster_assets/final_roboto_v3"
os.makedirs(OUT_DIR, exist_ok=True)

# -------------------------------------------------------------------------
# 1. FETCH OFFICIAL GOOGLE ROBOTO TTF WEIGHTS FOR LOCKED 300-DPI PNG EXPORT
# -------------------------------------------------------------------------
def fetch_roboto_font_css():
    """Fetches Roboto 400/500/700/400i/700i TTFs from Google Fonts and embeds as base64."""
    url = "https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,400;0,500;0,700;1,400;1,700&display=swap"
    # Classic UA causes Google Fonts to serve .ttf files directly (ideal for SVG data-URI canvas export)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; MSIE 10.0; Windows NT 6.1)"})
    try:
        css = urllib.request.urlopen(req, timeout=10).read().decode("utf-8")
        def embed_url(match):
            font_url = match.group(1).strip("'\"")
            data = urllib.request.urlopen(font_url, timeout=10).read()
            b64 = base64.b64encode(data).decode("ascii")
            return f"url(data:font/ttf;base64,{b64})"
        embedded_css = re.sub(r"url\((https://[^)]+)\)", embed_url, css)
        print("[OK] Embedded authentic Google Roboto TTF weights for pixel-locked 300-DPI PNG export.")
        return embedded_css
    except Exception as exc:
        print(f"[WARN] Could not fetch Google Roboto TTFs ({exc}); falling back to system Roboto/Arial.")
        return ""

FONT = "Roboto, Arial, Helvetica, sans-serif"

# Flat Theme Palette (Zero Gradients, Zero Dark Headers)
BANNER_BL    = "#77A1D5"
ICE_FILL     = "#E9F2FC"
ICE_LIGHT    = "#F4F8FD"
ICE_BORDER   = "#A8C5E8"
HAIRLINE     = "#D6E3F3"
HDR_INK      = "#2C435E"
SUB_INK      = "#526982"
BODY_INK     = "#1F2937"
DATA_BLUE    = "#2563EB"
DATA_BLUE_BG = "#EFF6FF"
DATA_RED     = "#DC3545"
DATA_RED_BG  = "#FEF2F2"
DATA_RED_BD  = "#F5B7BC"
DATA_SLATE   = "#64748B"
DATA_SL_BG   = "#F1F5F9"
DATA_SL_BD   = "#CBD5E1"

# -------------------------------------------------------------------------
# 2. CENTRAL VERTICAL COLUMN (908 x 1475 pt = 32.03 x 52.03 cm)
#    - No tiny outer header bar; all 4 zone headings 24 pt Roboto Bold
#    - Zero figure legends; zero Phase Removal duplication (full-width Zone D)
# -------------------------------------------------------------------------
def build_central_column_svg(embedded_font_css=""):
    def y_slope(pct):
        return 858.0 - pct * 20.0

    def wilson(k, n, z=1.959964):
        p = k / n
        d = 1 + z * z / n
        c = (p + z * z / (2 * n)) / d
        h = z * np.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / d
        return 100 * p, 100 * max(0, c - h), 100 * min(1, c + h)

    p40, lo40, hi40 = wilson(2, 431)
    p80, lo80, hi80 = wilson(21, 431)
    x40, x80 = 278.0, 634.0

    traj_svg = []
    for _, v0, v1 in [("ITU", 1.12, 7.87), ("BEB", 0.00, 6.58), ("STU", 0.00, 5.49), ("PJL", 1.12, 4.49), ("GIH", 0.00, 0.00)]:
        traj_svg.append(
            f'<line x1="{x40:.1f}" y1="{y_slope(v0):.1f}" x2="{x80:.1f}" y2="{y_slope(v1):.1f}" '
            f'stroke="{BANNER_BL}" stroke-width="1.6" stroke-dasharray="5 4" opacity="0.65"/>'
        )
        traj_svg.append(f'<circle cx="{x80:.1f}" cy="{y_slope(v1):.1f}" r="3.5" fill="{BANNER_BL}"/>')

    # SAS Proportional Cohort Ribbon (Flat Blue, 19 pt Bold inside)
    sas_bar_svg = []
    cur_x, total_w = 32.0, 382.0
    for c_lbl, n_c in [("GIH", 103), ("ITU", 102), ("STU", 102), ("PJL", 96), ("BEB", 86)]:
        seg_w = total_w * (n_c / 489.0)
        sas_bar_svg.append(
            f'<rect x="{cur_x:.1f}" y="112" width="{seg_w - 3:.1f}" height="46" rx="5" fill="{DATA_BLUE}"/>'
            f'<text x="{cur_x + (seg_w - 3)/2:.1f}" y="142" text-anchor="middle" font-family="{FONT}" '
            f'font-size="19" font-weight="700" fill="#FFFFFF">{c_lbl}</text>'
        )
        cur_x += seg_w

    # 5-Cohort Forest Plot (0% -> 248, 18% -> 688)
    def x_for(pct):
        return 248.0 + pct * (440.0 / 18.0)

    cohorts_forest = [
        ("Telugu (ITU)",   7.87, 3.86, 15.36, "7/89", DATA_RED,   True),
        ("Bengali (BEB)",  6.58, 2.84, 14.49, "5/76", DATA_BLUE,  False),
        ("Tamil (STU)",    5.49, 2.37, 12.22, "5/91", DATA_BLUE,  False),
        ("Punjabi (PJL)",  4.49, 1.76, 10.99, "4/89", DATA_BLUE,  False),
        ("Gujarati (GIH)", 0.00, 0.00,  4.28, "0/86", DATA_SLATE, False),
    ]
    forest_rows_svg = []
    for idx, (lbl, est, lo, hi, frac, col, is_hi) in enumerate(cohorts_forest):
        yy = 990.0 + idx * 38.0
        x_lo, x_hi, x_est = x_for(lo), x_for(hi), x_for(est)
        if idx % 2 == 0:
            forest_rows_svg.append(f'<rect x="32" y="{yy - 17:.1f}" width="844" height="34" rx="6" fill="{ICE_LIGHT}"/>')
        fw = "700" if (is_hi or est == 0.0) else "500"
        lcol = DATA_RED if is_hi else (DATA_SLATE if est == 0.0 else BODY_INK)
        forest_rows_svg.append(
            f'<text x="228" y="{yy + 7:.1f}" text-anchor="end" font-family="{FONT}" '
            f'font-size="20" font-weight="{fw}" fill="{lcol}">{lbl}</text>'
        )
        forest_rows_svg.append(f'<line x1="{x_lo:.1f}" y1="{yy:.1f}" x2="{x_hi:.1f}" y2="{yy:.1f}" stroke="{col}" stroke-width="3.4" stroke-linecap="round"/>')
        forest_rows_svg.append(f'<line x1="{x_lo:.1f}" y1="{yy - 6:.1f}" x2="{x_lo:.1f}" y2="{yy + 6:.1f}" stroke="{col}" stroke-width="2.4"/>')
        forest_rows_svg.append(f'<line x1="{x_hi:.1f}" y1="{yy - 6:.1f}" x2="{x_hi:.1f}" y2="{yy + 6:.1f}" stroke="{col}" stroke-width="2.4"/>')
        if est == 0.0:
            forest_rows_svg.append(f'<circle cx="{x_est:.1f}" cy="{yy:.1f}" r="8.5" fill="#FFFFFF" stroke="{DATA_SLATE}" stroke-width="3.2"/>')
        else:
            forest_rows_svg.append(f'<circle cx="{x_est:.1f}" cy="{yy:.1f}" r="9" fill="{col}" stroke="#FFFFFF" stroke-width="2.2"/>')
        vcol = DATA_RED if is_hi else (DATA_SLATE if est == 0.0 else BODY_INK)
        forest_rows_svg.append(
            f'<text x="706" y="{yy + 7:.1f}" font-family="{FONT}" font-size="20" font-weight="700" fill="{vcol}">{est:.2f}%</text>'
            f'<text x="786" y="{yy + 7:.1f}" font-family="{FONT}" font-size="18" font-weight="500" fill="{DATA_SLATE}">({frac})</text>'
        )

    forest_ticks = []
    for tk in [0, 5, 10, 15]:
        xt = x_for(tk)
        forest_ticks.append(
            f'<line x1="{xt:.1f}" y1="968" x2="{xt:.1f}" y2="1156" stroke="{HAIRLINE}" stroke-width="1.2" stroke-dasharray="3 3"/>'
            f'<text x="{xt:.1f}" y="1174" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="500" fill="{SUB_INK}">{tk}%</text>'
        )

    # Full-Width Zone D Marker Strips (5 vs 4)
    sq5 = [f'<rect x="{208 + i * 46}" y="1310" width="38" height="38" rx="7" fill="{DATA_SLATE}"/>' for i in range(5)]
    sq4 = [f'<rect x="{208 + i * 46}" y="1366" width="38" height="38" rx="7" fill="{DATA_BLUE}"/>' for i in range(4)]
    sq4.append(f'<rect x="{208 + 4 * 46}" y="1366" width="38" height="38" rx="7" fill="#FFFFFF" stroke="{DATA_SLATE}" stroke-width="2.2" stroke-dasharray="5 3"/>')
    sq4.append(f'<text x="{208 + 4 * 46 + 19}" y="1392" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="700" fill="{DATA_SLATE}">−</text>')

    style_block = f"<style>{embedded_font_css}</style>" if embedded_font_css else ""

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 908 1475" width="908" height="1475">
  <defs>
    {style_block}
    <marker id="cc_arr_blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{DATA_BLUE}"/>
    </marker>
    <marker id="cc_arr_red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{DATA_RED}"/>
    </marker>
  </defs>

  <!-- Crisp Borderless-Header Frame -->
  <rect x="2" y="2" width="904" height="1471" rx="18" fill="#FFFFFF" stroke="{ICE_BORDER}" stroke-width="2.2"/>

  <!-- ZONE A: REFERENCE GENOMES & PHARMACOGENES -->
  <g id="zoneA-cohorts-genes">
    <text x="32" y="52" font-family="{FONT}" font-size="24" font-weight="700" fill="{HDR_INK}">A. REFERENCE GENOMES &amp; PHARMACOGENES</text>

    <text x="32" y="94" font-family="{FONT}" font-size="20" font-weight="700" fill="{BODY_INK}">992 GRCh38 Genomes (1000G 30×)</text>
    {"".join(sas_bar_svg)}
    <text x="32" y="186" font-family="{FONT}" font-size="19" font-weight="700" fill="{DATA_BLUE}">489 South Asian (5 Cohorts)</text>

    <rect x="32" y="206" width="386" height="44" rx="5" fill="{DATA_SLATE}"/>
    <text x="225" y="235" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="700" fill="#FFFFFF">503 European (EUR)</text>

    <line x1="438" y1="80" x2="438" y2="256" stroke="{HAIRLINE}" stroke-width="1.8"/>

    <!-- CYP2C19 -->
    <text x="458" y="121" font-family="{FONT}" font-size="20" font-weight="700" font-style="italic" fill="{BODY_INK}">CYP2C19</text>
    <line x1="564" y1="114" x2="676" y2="114" stroke="{DATA_BLUE}" stroke-width="2.4"/>
    <rect x="570" y="106" width="12" height="16" rx="2" fill="{DATA_BLUE}"/>
    <rect x="592" y="106" width="9" height="16" rx="2" fill="{DATA_BLUE}"/>
    <rect x="612" y="106" width="15" height="16" rx="2" fill="{DATA_BLUE}"/>
    <rect x="638" y="106" width="10" height="16" rx="2" fill="{DATA_BLUE}"/>
    <rect x="658" y="106" width="13" height="16" rx="2" fill="{DATA_BLUE}"/>
    <line x1="682" y1="114" x2="708" y2="114" stroke="{DATA_BLUE}" stroke-width="2.4" marker-end="url(#cc_arr_blue)"/>
    <rect x="716" y="92" width="160" height="44" rx="9" fill="{ICE_FILL}" stroke="{ICE_BORDER}" stroke-width="1.5"/>
    <text x="796" y="121" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="700" fill="{HDR_INK}">Clopidogrel</text>

    <!-- SLCO1B1 -->
    <text x="458" y="181" font-family="{FONT}" font-size="20" font-weight="700" font-style="italic" fill="{BODY_INK}">SLCO1B1</text>
    <line x1="564" y1="174" x2="676" y2="174" stroke="{DATA_BLUE}" stroke-width="2.4"/>
    <rect x="568" y="166" width="10" height="16" rx="2" fill="{DATA_BLUE}"/>
    <rect x="588" y="166" width="14" height="16" rx="2" fill="{DATA_BLUE}"/>
    <rect x="612" y="166" width="10" height="16" rx="2" fill="{DATA_BLUE}"/>
    <rect x="632" y="166" width="14" height="16" rx="2" fill="{DATA_BLUE}"/>
    <rect x="656" y="166" width="16" height="16" rx="2" fill="{DATA_BLUE}"/>
    <line x1="682" y1="174" x2="708" y2="174" stroke="{DATA_BLUE}" stroke-width="2.4" marker-end="url(#cc_arr_blue)"/>
    <rect x="716" y="152" width="160" height="44" rx="9" fill="{ICE_FILL}" stroke="{ICE_BORDER}" stroke-width="1.5"/>
    <text x="796" y="181" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="700" fill="{HDR_INK}">Statins</text>

    <!-- ABCG2 -->
    <text x="458" y="241" font-family="{FONT}" font-size="20" font-weight="700" font-style="italic" fill="{BODY_INK}">ABCG2</text>
    <line x1="564" y1="234" x2="676" y2="234" stroke="{DATA_BLUE}" stroke-width="2.4"/>
    <rect x="572" y="226" width="13" height="16" rx="2" fill="{DATA_BLUE}"/>
    <rect x="596" y="226" width="12" height="16" rx="2" fill="{DATA_BLUE}"/>
    <rect x="620" y="226" width="16" height="16" rx="2" fill="{DATA_BLUE}"/>
    <rect x="650" y="226" width="16" height="16" rx="2" fill="{DATA_BLUE}"/>
    <line x1="682" y1="234" x2="708" y2="234" stroke="{DATA_BLUE}" stroke-width="2.4" marker-end="url(#cc_arr_blue)"/>
    <rect x="716" y="212" width="160" height="44" rx="9" fill="{ICE_FILL}" stroke="{ICE_BORDER}" stroke-width="1.5"/>
    <text x="796" y="241" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="700" fill="{HDR_INK}">Rosuvastatin</text>
  </g>

  <line x1="32" y1="280" x2="876" y2="280" stroke="{HAIRLINE}" stroke-width="2"/>

  <!-- ZONE B: GRCh38 STRICT-MASK AUDIT -->
  <g id="zoneB-mask-audit">
    <text x="32" y="320" font-family="{FONT}" font-size="24" font-weight="700" fill="{HDR_INK}">B. GRCh38 STRICT-MASK AUDIT</text>

    <!-- Input Box: 34 Missing Sites -->
    <rect x="32" y="362" width="120" height="172" rx="12" fill="{DATA_SL_BG}" stroke="{DATA_SL_BD}" stroke-width="1.8"/>
    <text x="92" y="432" text-anchor="middle" font-family="{FONT}" font-size="50" font-weight="700" fill="{BODY_INK}">34</text>
    <text x="92" y="476" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="700" fill="{BODY_INK}">Missing</text>
    <text x="92" y="502" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="500" fill="{SUB_INK}">Sites</text>

    <rect x="152" y="402" width="38" height="92" fill="{DATA_SL_BD}" opacity="0.6"/>

    <!-- Vertical STRICT MASK Gate -->
    <rect x="190" y="346" width="42" height="202" rx="10" fill="{BANNER_BL}"/>
    <text x="211" y="447" text-anchor="middle" font-family="{FONT}" font-size="18" font-weight="700" fill="#FFFFFF" letter-spacing="1" transform="rotate(-90 211 447)">STRICT MASK</text>

    <!-- Proportional Flat Ribbons -->
    <path d="M 232 402 C 276 402, 276 356, 314 356 L 314 432 C 276 432, 276 474, 232 474 Z" fill="{DATA_BLUE}" opacity="0.28"/>
    <path d="M 232 476 C 276 476, 276 496, 314 496 L 314 514 C 276 514, 276 490, 232 490 Z" fill="{DATA_RED}" opacity="0.45"/>

    <!-- Upper Outcome: 30 Accessible -->
    <rect x="314" y="346" width="272" height="98" rx="12" fill="{DATA_BLUE_BG}" stroke="{DATA_BLUE}" stroke-width="1.8"/>
    <text x="332" y="410" font-family="{FONT}" font-size="44" font-weight="700" fill="{DATA_BLUE}">30</text>
    <text x="398" y="384" font-family="{FONT}" font-size="20" font-weight="700" fill="{BODY_INK}">Accessible</text>
    <text x="398" y="416" font-family="{FONT}" font-size="20" font-weight="700" fill="{DATA_BLUE}">→ Ref (0|0)</text>

    <!-- Lower Outcome: 4 Inaccessible -->
    <rect x="314" y="458" width="272" height="90" rx="12" fill="{DATA_RED_BG}" stroke="{DATA_RED_BD}" stroke-width="1.8"/>
    <text x="342" y="518" font-family="{FONT}" font-size="44" font-weight="700" fill="{DATA_RED}">4</text>
    <text x="394" y="494" font-family="{FONT}" font-size="19" font-weight="700" fill="{DATA_RED}">Inaccessible → ./.</text>
    <text x="394" y="524" font-family="{FONT}" font-size="18" font-weight="500" fill="{SUB_INK}"><tspan font-style="italic">CYP2C19</tspan> missing</text>

    <line x1="604" y1="346" x2="604" y2="552" stroke="{HAIRLINE}" stroke-width="1.8"/>

    <!-- Right: SLCO1B1 Calling Lift -->
    <text x="742" y="364" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="700" fill="{HDR_INK}"><tspan font-style="italic">SLCO1B1</tspan> Calling</text>

    <line x1="662" y1="394" x2="662" y2="534" stroke="{HAIRLINE}" stroke-width="3" stroke-linecap="round"/>
    <text x="650" y="399" text-anchor="end" font-family="{FONT}" font-size="14" font-weight="500" fill="{SUB_INK}">100%</text>
    <text x="650" y="538" text-anchor="end" font-family="{FONT}" font-size="14" font-weight="500" fill="{SUB_INK}">0%</text>

    <line x1="662" y1="488" x2="662" y2="414" stroke="{DATA_BLUE}" stroke-width="5.5" marker-end="url(#cc_arr_blue)"/>

    <circle cx="662" cy="488" r="9.5" fill="#FFFFFF" stroke="{DATA_SLATE}" stroke-width="3.2"/>
    <text x="688" y="496" font-family="{FONT}" font-size="30" font-weight="700" fill="{DATA_SLATE}">32.9%</text>
    <text x="688" y="522" font-family="{FONT}" font-size="19" font-weight="500" fill="{SUB_INK}">Variant-only</text>

    <circle cx="662" cy="397" r="10.5" fill="{DATA_BLUE}" stroke="#FFFFFF" stroke-width="2.6"/>
    <text x="688" y="406" font-family="{FONT}" font-size="36" font-weight="700" fill="{DATA_BLUE}">98.2%</text>
    <text x="688" y="432" font-family="{FONT}" font-size="19" font-weight="700" fill="{BODY_INK}">Mask-verified</text>

    <rect x="782" y="444" width="96" height="32" rx="16" fill="{DATA_BLUE_BG}" stroke="{ICE_BORDER}" stroke-width="1.5"/>
    <text x="830" y="466" text-anchor="middle" font-family="{FONT}" font-size="18" font-weight="700" fill="{DATA_BLUE}">+65.3 pp</text>
  </g>

  <line x1="32" y1="574" x2="876" y2="574" stroke="{HAIRLINE}" stroke-width="2"/>

  <!-- ZONE C: DOSE ESCALATION & COHORT STRATIFICATION -->
  <g id="zoneC-dose-cohorts">
    <text x="32" y="614" font-family="{FONT}" font-size="24" font-weight="700" fill="{HDR_INK}">C. DOSE ESCALATION &amp; SAS COHORTS</text>

    <!-- Slope Gridlines (0%, 4%, 8%) -->
    <line x1="208" y1="{y_slope(0):.1f}" x2="684" y2="{y_slope(0):.1f}" stroke="{DATA_SLATE}" stroke-width="1.6"/>
    <line x1="208" y1="{y_slope(4):.1f}" x2="684" y2="{y_slope(4):.1f}" stroke="{HAIRLINE}" stroke-width="1.3" stroke-dasharray="4 4"/>
    <line x1="208" y1="{y_slope(8):.1f}" x2="684" y2="{y_slope(8):.1f}" stroke="{HAIRLINE}" stroke-width="1.3" stroke-dasharray="4 4"/>
    <text x="196" y="{y_slope(0) + 5:.1f}" text-anchor="end" font-family="{FONT}" font-size="15" font-weight="500" fill="{SUB_INK}">0%</text>
    <text x="196" y="{y_slope(4) + 5:.1f}" text-anchor="end" font-family="{FONT}" font-size="15" font-weight="500" fill="{SUB_INK}">4%</text>
    <text x="196" y="{y_slope(8) + 5:.1f}" text-anchor="end" font-family="{FONT}" font-size="15" font-weight="500" fill="{SUB_INK}">8%</text>

    {"".join(traj_svg)}

    <polygon points="{x40:.1f},{y_slope(lo40):.1f} {x40:.1f},{y_slope(hi40):.1f} {x80:.1f},{y_slope(hi80):.1f} {x80:.1f},{y_slope(lo80):.1f}"
             fill="{DATA_RED}" opacity="0.10"/>
    <line x1="{x40:.1f}" y1="{y_slope(p40):.1f}" x2="{x80:.1f}" y2="{y_slope(p80):.1f}"
          stroke="{DATA_RED}" stroke-width="6.5" stroke-linecap="round"/>

    <!-- Wilson 95% CI Error Bars -->
    <line x1="{x40:.1f}" y1="{y_slope(lo40):.1f}" x2="{x40:.1f}" y2="{y_slope(hi40):.1f}" stroke="{DATA_SLATE}" stroke-width="2.6"/>
    <line x1="{x40 - 8:.1f}" y1="{y_slope(lo40):.1f}" x2="{x40 + 8:.1f}" y2="{y_slope(lo40):.1f}" stroke="{DATA_SLATE}" stroke-width="2.4"/>
    <line x1="{x40 - 8:.1f}" y1="{y_slope(hi40):.1f}" x2="{x40 + 8:.1f}" y2="{y_slope(hi40):.1f}" stroke="{DATA_SLATE}" stroke-width="2.4"/>

    <line x1="{x80:.1f}" y1="{y_slope(lo80):.1f}" x2="{x80:.1f}" y2="{y_slope(hi80):.1f}" stroke="{DATA_RED}" stroke-width="2.8"/>
    <line x1="{x80 - 8:.1f}" y1="{y_slope(lo80):.1f}" x2="{x80 + 8:.1f}" y2="{y_slope(lo80):.1f}" stroke="{DATA_RED}" stroke-width="2.4"/>
    <line x1="{x80 - 8:.1f}" y1="{y_slope(hi80):.1f}" x2="{x80 + 8:.1f}" y2="{y_slope(hi80):.1f}" stroke="{DATA_RED}" stroke-width="2.4"/>

    <circle cx="{x40:.1f}" cy="{y_slope(p40):.1f}" r="11" fill="{DATA_SLATE}" stroke="#FFFFFF" stroke-width="3"/>
    <circle cx="{x80:.1f}" cy="{y_slope(p80):.1f}" r="19" fill="{DATA_RED}" opacity="0.16"/>
    <circle cx="{x80:.1f}" cy="{y_slope(p80):.1f}" r="12.5" fill="{DATA_RED}" stroke="#FFFFFF" stroke-width="3"/>

    <!-- Endpoint Stats -->
    <text x="160" y="836" text-anchor="end" font-family="{FONT}" font-size="38" font-weight="700" fill="{BODY_INK}">0.46%</text>
    <text x="160" y="864" text-anchor="end" font-family="{FONT}" font-size="19" font-weight="500" fill="{SUB_INK}">2 / 431</text>

    <text x="674" y="768" font-family="{FONT}" font-size="44" font-weight="700" fill="{DATA_RED}">4.87%</text>
    <text x="674" y="798" font-family="{FONT}" font-size="20" font-weight="700" fill="{BODY_INK}">21 / 431</text>
    <text x="674" y="824" font-family="{FONT}" font-size="18" font-weight="500" fill="{SUB_INK}">CI: 3.2–7.3%</text>

    <!-- Hero 10.5x Callout -->
    <rect x="208" y="636" width="356" height="108" rx="14" fill="{DATA_RED_BG}" stroke="{DATA_RED_BD}" stroke-width="2"/>
    <text x="386" y="692" text-anchor="middle" font-family="{FONT}" font-size="54" font-weight="700" fill="{DATA_RED}">10.5×</text>
    <text x="386" y="726" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="700" fill="{BODY_INK}">Dual-alert rise (<tspan font-style="italic">p</tspan> = 5.38 × 10⁻⁵)</text>
    <line x1="444" y1="744" x2="466" y2="784" stroke="{DATA_RED}" stroke-width="2.6" marker-end="url(#cc_arr_red)"/>

    <!-- Dose Pills -->
    <rect x="170" y="874" width="216" height="40" rx="9" fill="{DATA_SL_BG}" stroke="{DATA_SL_BD}" stroke-width="1.5"/>
    <text x="278" y="901" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="700" fill="{BODY_INK}">Atorvastatin 40 mg</text>
    <rect x="526" y="874" width="216" height="40" rx="9" fill="{DATA_RED_BG}" stroke="{DATA_RED_BD}" stroke-width="1.6"/>
    <text x="634" y="901" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="700" fill="{DATA_RED}">Atorvastatin 80 mg</text>

    <!-- C2: Unpooled 5-Cohort Forest Plot -->
    <text x="32" y="954" font-family="{FONT}" font-size="21" font-weight="700" fill="{HDR_INK}">Unpooled Cohorts at 80 mg (95% CI)</text>
    <text x="876" y="954" text-anchor="end" font-family="{FONT}" font-size="19" font-weight="700" fill="{DATA_RED}">ITU vs. GIH: <tspan font-style="italic">p</tspan> = 0.0139</text>

    {"".join(forest_ticks)}
    {"".join(forest_rows_svg)}

    <line x1="{x_for(4.87):.1f}" y1="968" x2="{x_for(4.87):.1f}" y2="1158" stroke="{HDR_INK}" stroke-width="2.2" stroke-dasharray="6 4"/>
    <rect x="{x_for(4.87) - 96:.1f}" y="1182" width="210" height="30" rx="7" fill="{ICE_FILL}" stroke="{ICE_BORDER}" stroke-width="1.3"/>
    <text x="{x_for(4.87) + 9:.1f}" y="1203" text-anchor="middle" font-family="{FONT}" font-size="18" font-weight="700" fill="{HDR_INK}">Pooled SAS: 4.87%</text>
  </g>

  <line x1="32" y1="1224" x2="876" y2="1224" stroke="{HAIRLINE}" stroke-width="2"/>

  <!-- ZONE D: FULL-WIDTH MARKER PANEL COMPRESSION (ZERO PHASE DUPLICATION) -->
  <g id="zoneD-panel-compression">
    <text x="32" y="1264" font-family="{FONT}" font-size="24" font-weight="700" fill="{HDR_INK}">D. MARKER PANEL COMPRESSION (SAS)</text>
    <text x="32" y="1294" font-family="{FONT}" font-size="18.5" font-weight="500" fill="{SUB_INK}">17 polymorphic SAS sites → Greedy max–min · 5-fold LOCO</text>

    <text x="32" y="1337" font-family="{FONT}" font-size="20" font-weight="700" fill="{DATA_SLATE}">5-Marker Comp.</text>
    {"".join(sq5)}
    <text x="444" y="1341" font-family="{FONT}" font-size="34" font-weight="700" fill="{DATA_SLATE}">80.98%</text>

    <text x="32" y="1393" font-family="{FONT}" font-size="20" font-weight="700" fill="{BODY_INK}">4-Marker Panel</text>
    {"".join(sq4)}
    <text x="444" y="1397" font-family="{FONT}" font-size="34" font-weight="700" fill="{DATA_BLUE}">80.91%</text>

    <!-- Right Parity Callout Box -->
    <rect x="596" y="1308" width="280" height="96" rx="12" fill="{DATA_BLUE_BG}" stroke="{DATA_BLUE}" stroke-width="1.8"/>
    <text x="736" y="1348" text-anchor="middle" font-family="{FONT}" font-size="24" font-weight="700" fill="{DATA_BLUE}">Δ −0.07 pp Parity</text>
    <text x="736" y="1384" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="700" fill="{BODY_INK}">−1 Marker · LOCO J = 0.87</text>

    <!-- Full-Width 4-Marker Key Strip -->
    <rect x="32" y="1420" width="844" height="38" rx="9" fill="{ICE_FILL}" stroke="{ICE_BORDER}" stroke-width="1.4"/>
    <text x="454" y="1446" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="700" fill="{HDR_INK}">4-Marker Key:  <tspan font-style="italic">CYP2C19</tspan> *2, *3  ·  <tspan font-style="italic">SLCO1B1</tspan> *5  ·  <tspan font-style="italic">ABCG2</tspan> Q141K</text>
  </g>
</svg>
'''

# -------------------------------------------------------------------------
# 3. BOTTOM-CENTER WORKFLOW & QR STRIP (908 x 335 pt = 32.03 x 11.82 cm)
#    - Zero repeated stats (replaces duplicated 98.2% card with Reproducible Workflow)
#    - 23-24 pt Roboto Bold headings; 18-19.5 pt labels; zero "3D Demo" text
# -------------------------------------------------------------------------
def build_bottom_workflow_qr_svg(embedded_font_css=""):
    style_block = f"<style>{embedded_font_css}</style>" if embedded_font_css else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 908 335" width="908" height="335">
  <defs>{style_block}</defs>

  <rect x="2" y="2" width="904" height="331" rx="16" fill="{ICE_LIGHT}" stroke="{ICE_BORDER}" stroke-width="2.2"/>

  <!-- LEFT PANEL: GENERALIZABLE REPRODUCIBLE WORKFLOW (NO REPEATED STATS) -->
  <g id="workflow-panel">
    <rect x="16" y="16" width="554" height="303" rx="12" fill="#FFFFFF" stroke="{ICE_BORDER}" stroke-width="1.6"/>
    <text x="36" y="54" font-family="{FONT}" font-size="24" font-weight="700" fill="{HDR_INK}">REPRODUCIBLE WORKFLOW</text>
    <line x1="36" y1="68" x2="550" y2="68" stroke="{BANNER_BL}" stroke-width="2.4"/>

    <!-- Step 1 -->
    <circle cx="58" cy="108" r="19" fill="{DATA_BLUE}"/>
    <text x="58" y="115" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="700" fill="#FFFFFF">1</text>
    <text x="92" y="103" font-family="{FONT}" font-size="19.5" font-weight="700" fill="{BODY_INK}">Ancestry-Stratified WGS Input</text>
    <text x="92" y="128" font-family="{FONT}" font-size="18" font-weight="500" fill="{SUB_INK}">Unpooled GRCh38 reference cohorts</text>

    <line x1="58" y1="129" x2="58" y2="165" stroke="{ICE_BORDER}" stroke-width="2.5"/>

    <!-- Step 2 -->
    <circle cx="58" cy="186" r="19" fill="{DATA_BLUE}"/>
    <text x="58" y="193" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="700" fill="#FFFFFF">2</text>
    <text x="92" y="181" font-family="{FONT}" font-size="19.5" font-weight="700" fill="{BODY_INK}">Strict-Mask QC &amp; PharmCAT</text>
    <text x="92" y="206" font-family="{FONT}" font-size="18" font-weight="500" fill="{SUB_INK}">Accessibility-gated calls &amp; CPIC rules</text>

    <line x1="58" y1="207" x2="58" y2="243" stroke="{ICE_BORDER}" stroke-width="2.5"/>

    <!-- Step 3 -->
    <circle cx="58" cy="264" r="19" fill="{DATA_BLUE}"/>
    <text x="58" y="271" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="700" fill="#FFFFFF">3</text>
    <text x="92" y="259" font-family="{FONT}" font-size="19.5" font-weight="700" fill="{BODY_INK}">Dose Alerts &amp; Lean Panel Design</text>
    <text x="92" y="284" font-family="{FONT}" font-size="18" font-weight="500" fill="{SUB_INK}">Extensible to other CPIC drug–gene pairs</text>
  </g>

  <!-- RIGHT PANEL: LARGE HIGH-CONTRAST QR PORTAL (NO 3D DEMO TEXT) -->
  <g id="qr-panel">
    <rect x="586" y="16" width="306" height="303" rx="12" fill="#FFFFFF" stroke="{DATA_BLUE}" stroke-width="1.8"/>
    <text x="739" y="52" text-anchor="middle" font-family="{FONT}" font-size="23" font-weight="700" fill="{DATA_BLUE}">SCAN: REFS &amp; AUDIT</text>

    <!-- 168 x 168 pt (5.93 x 5.93 cm physical) pure white ISO quiet zone -->
    <rect x="655" y="68" width="168" height="168" fill="#FFFFFF" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <path id="qr-matrix-path" d="" fill="#000000" shape-rendering="crispEdges"/>

    <text x="739" y="268" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="700" fill="{BODY_INK}">References [1–5]</text>
    <text x="739" y="295" text-anchor="middle" font-family="{FONT}" font-size="18" font-weight="500" fill="{SUB_INK}">Pipeline &amp; Tables</text>
  </g>
</svg>
'''

# -------------------------------------------------------------------------
# 4. GAP ANALYSIS STRIP (922 x 337 pt = 32.53 x 11.89 cm)
#    - No outer bar; 24 pt Roboto Bold headings; 18-19 pt callouts; zero overlap
# -------------------------------------------------------------------------
def build_gap_analysis_svg(embedded_font_css=""):
    def x_gap(pct):
        return 42.0 + pct * (430.0 / 22.0)

    x_eur_g = x_gap(9.28)
    x_sas_g = x_gap(18.81)

    def x_ph(pct):
        return 590.0 + pct * (264.0 / 2.2)

    x_sas_p = x_ph(0.00)
    x_eur_p = x_ph(1.59)
    style_block = f"<style>{embedded_font_css}</style>" if embedded_font_css else ""

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 922 337" width="922" height="337">
  <defs>{style_block}</defs>

  <rect x="2" y="2" width="918" height="333" rx="16" fill="#FFFFFF" stroke="{ICE_BORDER}" stroke-width="2.2"/>
  <line x1="504" y1="18" x2="504" y2="319" stroke="{ICE_BORDER}" stroke-width="2"/>

  <!-- LEFT PANEL: CATALOG GAP DUMBBELL -->
  <g id="gap-dumbbell-panel">
    <text x="26" y="46" font-family="{FONT}" font-size="24" font-weight="700" fill="{HDR_INK}">CATALOG GAP (UNCALLED)</text>

    <line x1="{x_gap(0):.1f}" y1="74" x2="{x_gap(0):.1f}" y2="202" stroke="{DATA_SLATE}" stroke-width="2"/>
    <line x1="{x_gap(10):.1f}" y1="78" x2="{x_gap(10):.1f}" y2="198" stroke="{HAIRLINE}" stroke-width="1.3" stroke-dasharray="4 4"/>
    <line x1="{x_gap(20):.1f}" y1="78" x2="{x_gap(20):.1f}" y2="198" stroke="{HAIRLINE}" stroke-width="1.3" stroke-dasharray="4 4"/>
    <text x="{x_gap(0):.1f}" y="220" text-anchor="middle" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{SUB_INK}">0%</text>
    <text x="{x_gap(10):.1f}" y="220" text-anchor="middle" font-family="{FONT}" font-size="14.5" font-weight="500" fill="{SUB_INK}">10%</text>
    <text x="{x_gap(20):.1f}" y="220" text-anchor="middle" font-family="{FONT}" font-size="14.5" font-weight="500" fill="{SUB_INK}">20%</text>

    <line x1="{x_gap(0):.1f}" y1="142" x2="480" y2="142" stroke="{HAIRLINE}" stroke-width="2.6"/>
    <line x1="{x_eur_g:.1f}" y1="142" x2="{x_sas_g:.1f}" y2="142" stroke="{DATA_RED}" stroke-width="8" stroke-linecap="round"/>

    <!-- ~2x gap pill cleanly below span -->
    <line x1="{(x_eur_g + x_sas_g)/2:.1f}" y1="148" x2="{(x_eur_g + x_sas_g)/2:.1f}" y2="168" stroke="{DATA_RED_BD}" stroke-width="1.8"/>
    <rect x="{(x_eur_g + x_sas_g)/2 - 49:.1f}" y="168" width="98" height="32" rx="16" fill="{DATA_RED_BG}" stroke="{DATA_RED_BD}" stroke-width="1.6"/>
    <text x="{(x_eur_g + x_sas_g)/2:.1f}" y="190" text-anchor="middle" font-family="{FONT}" font-size="18" font-weight="700" fill="{DATA_RED}">~2× gap</text>

    <!-- EUR 9.28% -->
    <circle cx="{x_eur_g:.1f}" cy="142" r="13" fill="{DATA_SLATE}" stroke="#FFFFFF" stroke-width="3"/>
    <text x="{x_eur_g - 22:.1f}" y="188" text-anchor="middle" font-family="{FONT}" font-size="18" font-weight="700" fill="{DATA_SLATE}">EUR</text>
    <text x="{x_eur_g - 6:.1f}" y="112" text-anchor="middle" font-family="{FONT}" font-size="29" font-weight="700" fill="{DATA_SLATE}">9.28%</text>

    <!-- SAS 18.81% -->
    <circle cx="{x_sas_g:.1f}" cy="142" r="20" fill="{DATA_RED}" opacity="0.16"/>
    <circle cx="{x_sas_g:.1f}" cy="142" r="14" fill="{DATA_RED}" stroke="#FFFFFF" stroke-width="3"/>
    <text x="{x_sas_g + 16:.1f}" y="188" text-anchor="middle" font-family="{FONT}" font-size="18" font-weight="700" fill="{DATA_RED}">SAS</text>
    <text x="{x_sas_g + 4:.1f}" y="112" text-anchor="middle" font-family="{FONT}" font-size="31" font-weight="700" fill="{DATA_RED}">18.81%</text>

    <!-- Denominator Clarification Box (18-18.5 pt Roboto) -->
    <rect x="24" y="236" width="460" height="82" rx="10" fill="{DATA_RED_BG}" stroke="{DATA_RED_BD}" stroke-width="1.6"/>
    <rect x="24" y="236" width="7" height="82" rx="3.5" fill="{DATA_RED}"/>
    <text x="44" y="268" font-family="{FONT}" font-size="18.5" font-weight="700" fill="{BODY_INK}">Gene evaluations — NOT % individuals</text>
    <text x="44" y="299" font-family="{FONT}" font-size="18" font-weight="700" fill="{DATA_RED}">Unassigned <tspan font-style="italic">CYP2C19</tspan> *40 &amp; <tspan font-style="italic">SLCO1B1</tspan> *54</text>
  </g>

  <!-- RIGHT PANEL: PHASE REMOVAL STEM PLOT -->
  <g id="phase-shift-panel">
    <text x="526" y="46" font-family="{FONT}" font-size="24" font-weight="700" fill="{HDR_INK}">PHASE REMOVAL (| → /)</text>

    <line x1="{x_sas_p:.1f}" y1="74" x2="{x_sas_p:.1f}" y2="202" stroke="{HDR_INK}" stroke-width="2.4"/>
    <line x1="{x_ph(1.0):.1f}" y1="78" x2="{x_ph(1.0):.1f}" y2="198" stroke="{HAIRLINE}" stroke-width="1.3" stroke-dasharray="4 4"/>
    <line x1="{x_ph(2.0):.1f}" y1="78" x2="{x_ph(2.0):.1f}" y2="198" stroke="{HAIRLINE}" stroke-width="1.3" stroke-dasharray="4 4"/>
    <text x="{x_sas_p:.1f}" y="220" text-anchor="middle" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{HDR_INK}">0%</text>
    <text x="{x_ph(1.0):.1f}" y="220" text-anchor="middle" font-family="{FONT}" font-size="14.5" font-weight="500" fill="{SUB_INK}">1%</text>
    <text x="{x_ph(2.0):.1f}" y="220" text-anchor="middle" font-family="{FONT}" font-size="14.5" font-weight="500" fill="{SUB_INK}">2%</text>

    <!-- SAS 0.00% -->
    <text x="572" y="122" text-anchor="end" font-family="{FONT}" font-size="19" font-weight="700" fill="{BODY_INK}">SAS</text>
    <circle cx="{x_sas_p:.1f}" cy="115" r="11.5" fill="#FFFFFF" stroke="{DATA_BLUE}" stroke-width="3.6"/>
    <text x="{x_sas_p + 22:.1f}" y="125" font-family="{FONT}" font-size="31" font-weight="700" fill="{DATA_BLUE}">0.00%</text>
    <text x="{x_sas_p + 122:.1f}" y="123" font-family="{FONT}" font-size="18" font-weight="500" fill="{SUB_INK}">(no shifts)</text>

    <!-- EUR 1.59% -->
    <text x="572" y="182" text-anchor="end" font-family="{FONT}" font-size="19" font-weight="700" fill="{SUB_INK}">EUR</text>
    <line x1="{x_sas_p:.1f}" y1="175" x2="{x_eur_p:.1f}" y2="175" stroke="{DATA_RED}" stroke-width="5" stroke-linecap="round"/>
    <circle cx="{x_eur_p:.1f}" cy="175" r="12" fill="{DATA_RED}" stroke="#FFFFFF" stroke-width="2.6"/>
    <text x="{x_eur_p + 20:.1f}" y="185" font-family="{FONT}" font-size="30" font-weight="700" fill="{DATA_RED}">1.59%</text>

    <!-- Takeaway Box (18-18.5 pt Roboto) -->
    <rect x="526" y="236" width="372" height="82" rx="10" fill="{DATA_BLUE_BG}" stroke="{ICE_BORDER}" stroke-width="1.6"/>
    <rect x="526" y="236" width="7" height="82" rx="3.5" fill="{DATA_BLUE}"/>
    <text x="546" y="268" font-family="{FONT}" font-size="18.5" font-weight="700" fill="{BODY_INK}">CPIC scoring buffers SAS swaps</text>
    <text x="546" y="299" font-family="{FONT}" font-size="18" font-weight="500" fill="{SUB_INK}">Supports unphased PCR panels</text>
  </g>
</svg>
'''

# Save clean lightweight editable SVGs (for Canva SVG upload if desired)
svg_cc_clean  = build_central_column_svg("")
svg_gap_clean = build_gap_analysis_svg("")
with open(os.path.join(OUT_DIR, "central_column_v3_roboto.svg"), "w", encoding="utf-8") as f:
    f.write(svg_cc_clean)
with open(os.path.join(OUT_DIR, "gap_analysis_strip_v3_roboto.svg"), "w", encoding="utf-8") as f:
    f.write(svg_gap_clean)

# Build embedded-Roboto versions for 100% font-locked 300-DPI PNG export in Chrome
font_css = fetch_roboto_font_css()
svg_cc_emb  = build_central_column_svg(font_css)
svg_qr_emb  = build_bottom_workflow_qr_svg(font_css)
svg_gap_emb = build_gap_analysis_svg(font_css)

# Pure-JS ISO/IEC 18004 QR Encoder (EC Level M, Versions 1..10)
QR_JS = r"""
const GF_EXP = new Uint8Array(512), GF_LOG = new Uint8Array(256);
{ let x = 1; for (let i = 0; i < 255; i++) { GF_EXP[i] = x; GF_LOG[x] = i; x <<= 1; if (x & 0x100) x ^= 0x11d; }
  for (let i = 255; i < 512; i++) GF_EXP[i] = GF_EXP[i - 255]; }
function gfMul(a, b) { return (a === 0 || b === 0) ? 0 : GF_EXP[GF_LOG[a] + GF_LOG[b]]; }
function rsEncode(data, ecLen) {
  let g = [1];
  for (let i = 0; i < ecLen; i++) {
    const ng = new Array(g.length + 1).fill(0), f = GF_EXP[i];
    for (let j = 0; j < g.length; j++) { ng[j] ^= g[j]; ng[j + 1] ^= gfMul(g[j], f); }
    g = ng;
  }
  let rem = new Array(ecLen).fill(0);
  for (const b of data) {
    const factor = b ^ rem[0]; rem.shift(); rem.push(0);
    for (let j = 0; j < ecLen; j++) rem[j] ^= gfMul(g[j + 1], factor);
  }
  return rem;
}
const VER_M = {
  1:{ec:10,blocks:[[1,16]],align:[]}, 2:{ec:16,blocks:[[1,28]],align:[6,18]},
  3:{ec:26,blocks:[[1,44]],align:[6,22]}, 4:{ec:18,blocks:[[2,32]],align:[6,26]},
  5:{ec:24,blocks:[[2,43]],align:[6,30]}, 6:{ec:16,blocks:[[4,27]],align:[6,34]},
  7:{ec:18,blocks:[[4,31]],align:[6,22,38]}, 8:{ec:22,blocks:[[2,38],[2,39]],align:[6,24,42]},
  9:{ec:22,blocks:[[3,36],[2,37]],align:[6,26,46]}, 10:{ec:26,blocks:[[4,43],[1,44]],align:[6,28,50]}
};
function makeQrMatrix(text) {
  const bytes = new TextEncoder().encode(text), n = bytes.length;
  let ver = null;
  for (let v = 1; v <= 10; v++) {
    const capCw = VER_M[v].blocks.reduce((s, b) => s + b[0] * b[1], 0);
    if (4 + (v <= 9 ? 8 : 16) + 8 * n <= capCw * 8) { ver = v; break; }
  }
  if (!ver) throw new Error("URL too long.");
  const { ec: ecLen, blocks, align } = VER_M[ver];
  const capCw = blocks.reduce((s, b) => s + b[0] * b[1], 0), ccBits = ver <= 9 ? 8 : 16;
  const bits = [], addBits = (val, len) => { for (let i = len - 1; i >= 0; i--) bits.push((val >> i) & 1); };
  addBits(0b0100, 4); addBits(n, ccBits);
  for (const b of bytes) addBits(b, 8);
  addBits(0, Math.min(4, capCw * 8 - bits.length));
  while (bits.length % 8 !== 0) bits.push(0);
  const cw = [];
  for (let i = 0; i < bits.length; i += 8) { let v = 0; for (let j = 0; j < 8; j++) v = (v << 1) | bits[i + j]; cw.push(v); }
  let pIdx = 0; while (cw.length < capCw) cw.push((pIdx++ % 2 === 0) ? 0xEC : 0x11);
  const dataBlocks = [], ecBlocks = []; let off = 0;
  for (const [nb, dcw] of blocks) for (let k = 0; k < nb; k++) {
    const blk = cw.slice(off, off + dcw); off += dcw;
    dataBlocks.push(blk); ecBlocks.push(rsEncode(blk, ecLen));
  }
  const finalCw = [], maxD = Math.max(...dataBlocks.map(b => b.length));
  for (let i = 0; i < maxD; i++) for (const blk of dataBlocks) if (i < blk.length) finalCw.push(blk[i]);
  for (let i = 0; i < ecLen; i++) for (const blk of ecBlocks) finalCw.push(blk[i]);
  const size = 17 + 4 * ver;
  const grid = Array.from({ length: size }, () => new Array(size).fill(0));
  const isFunc = Array.from({ length: size }, () => new Array(size).fill(false));
  const setFunc = (r, c, val) => { grid[r][c] = val ? 1 : 0; isFunc[r][c] = true; };
  const placeFinder = (r0, c0) => {
    for (let dr = -1; dr <= 7; dr++) for (let dc = -1; dc <= 7; dc++) {
      const r = r0 + dr, c = c0 + dc;
      if (r >= 0 && r < size && c >= 0 && c < size) {
        if (dr < 0 || dr > 6 || dc < 0 || dc > 6) setFunc(r, c, 0);
        else setFunc(r, c, dr === 0 || dr === 6 || dc === 0 || dc === 6 || (dr >= 2 && dr <= 4 && dc >= 2 && dc <= 4));
      }
    }
  };
  placeFinder(0, 0); placeFinder(0, size - 7); placeFinder(size - 7, 0);
  for (let i = 8; i < size - 8; i++) { setFunc(6, i, i % 2 === 0); setFunc(i, 6, i % 2 === 0); }
  for (const r0 of align) for (const c0 of align) if (!isFunc[r0][c0]) {
    for (let dr = -2; dr <= 2; dr++) for (let dc = -2; dc <= 2; dc++)
      setFunc(r0 + dr, c0 + dc, Math.abs(dr) === 2 || Math.abs(dc) === 2 || (dr === 0 && dc === 0));
  }
  for (let i = 0; i < 9; i++) if (i !== 6) { setFunc(8, i, 0); setFunc(i, 8, 0); }
  for (let i = 0; i < 8; i++) { setFunc(8, size - 1 - i, 0); setFunc(size - 1 - i, 8, 0); }
  setFunc(size - 8, 8, 1);
  if (ver >= 7) {
    const vBits = ver << 12; let rem = vBits;
    for (let i = 5; i >= 0; i--) if (rem & (1 << (i + 12))) rem ^= (0x1F25 << i);
    const vCode = vBits | rem;
    for (let i = 0; i < 18; i++) {
      const bit = (vCode >> i) & 1, r = Math.floor(i / 3), c = size - 11 + (i % 3);
      setFunc(r, c, bit); setFunc(c, r, bit);
    }
  }
  const bitStream = []; for (const byte of finalCw) for (let i = 7; i >= 0; i--) bitStream.push((byte >> i) & 1);
  let bIdx = 0, up = true, c = size - 1;
  while (c > 0) {
    if (c === 6) c--;
    for (let step = 0; step < size; step++) {
      const r = up ? (size - 1 - step) : step;
      for (const dc of [0, -1]) { const cc = c + dc; if (!isFunc[r][cc]) grid[r][cc] = bIdx < bitStream.length ? bitStream[bIdx++] : 0; }
    }
    up = !up; c -= 2;
  }
  const formatBits = (mid) => {
    const data5 = (0b00 << 3) | mid; let rem = data5 << 10;
    for (let i = 4; i >= 0; i--) if (rem & (1 << (i + 10))) rem ^= (0x537 << i);
    return ((data5 << 10) | rem) ^ 0x5412;
  };
  const masks = [
    (r,c)=>(r+c)%2===0, (r,c)=>r%2===0, (r,c)=>c%3===0, (r,c)=>(r+c)%3===0,
    (r,c)=>(Math.floor(r/2)+Math.floor(c/3))%2===0, (r,c)=>(r*c)%2+(r*c)%3===0,
    (r,c)=>((r*c)%2+(r*c)%3)%2===0, (r,c)=>((r+c)%2+(r*c)%3)%2===0
  ];
  const coords1 = [[8,0],[8,1],[8,2],[8,3],[8,4],[8,5],[8,7],[8,8],[7,8],[5,8],[4,8],[3,8],[2,8],[1,8],[0,8]];
  const coords2 = [[size-1,8],[size-2,8],[size-3,8],[size-4,8],[size-5,8],[size-6,8],[size-7,8],
                   [8,size-8],[8,size-7],[8,size-6],[8,size-5],[8,size-4],[8,size-3],[8,size-2],[8,size-1]];
  let bestM = null, bestPen = 1e9;
  for (let mid = 0; mid < 8; mid++) {
    const m = grid.map(row => row.slice()), fn = masks[mid];
    for (let r = 0; r < size; r++) for (let col = 0; col < size; col++) if (!isFunc[r][col] && fn(r, col)) m[r][col] ^= 1;
    const fb = formatBits(mid);
    for (let i = 0; i < 15; i++) {
      const bit = (fb >> (14 - i)) & 1;
      m[coords1[i][0]][coords1[i][1]] = bit; m[coords2[i][0]][coords2[i][1]] = bit;
    }
    let pen = 0, dark = 0;
    for (let r = 0; r < size; r++) {
      let run = 1;
      for (let col = 1; col < size; col++) { if (m[r][col] === m[r][col-1]) run++; else { if (run >= 5) pen += 3 + (run - 5); run = 1; } }
      if (run >= 5) pen += 3 + (run - 5);
    }
    for (let col = 0; col < size; col++) {
      let run = 1;
      for (let r = 1; r < size; r++) { if (m[r][col] === m[r-1][col]) run++; else { if (run >= 5) pen += 3 + (run - 5); run = 1; } }
      if (run >= 5) pen += 3 + (run - 5);
    }
    for (let r = 0; r < size - 1; r++) for (let col = 0; col < size - 1; col++)
      if (m[r][col]===m[r][col+1] && m[r][col]===m[r+1][col] && m[r][col]===m[r+1][col+1]) pen += 3;
    for (let r = 0; r < size; r++) for (let col = 0; col < size; col++) dark += m[r][col];
    pen += Math.floor(Math.abs(dark * 100 / (size * size) - 50) / 5) * 10;
    if (pen < bestPen) { bestPen = pen; bestM = m; }
  }
  return bestM;
}
function qrMatrixToPath(mat, bx, by, bsize, quiet = 4) {
  const n = mat.length, cell = bsize / (n + 2 * quiet), parts = [];
  for (let r = 0; r < n; r++) {
    let c = 0;
    while (c < n) {
      if (mat[r][c]) {
        const c0 = c; while (c < n && mat[r][c]) c++;
        const x = bx + (quiet + c0) * cell, y = by + (quiet + r) * cell, w = (c - c0) * cell;
        parts.push(`M${x.toFixed(2)},${y.toFixed(2)}h${(w + 0.04).toFixed(2)}v${(cell + 0.04).toFixed(2)}h${-(w + 0.04).toFixed(2)}z`);
      } else c++;
    }
  }
  return parts.join(" ");
}
"""

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Final Roboto Poster Graphics Exporter (300 DPI)</title>
  <link href="https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,400;0,500;0,700;1,400;1,700&display=swap" rel="stylesheet" />
  <style>
    body { font-family: 'Roboto', Arial, sans-serif; background: #E9F2FC; color: #1F2937; margin: 0; padding: 24px 16px; display: flex; flex-direction: column; align-items: center; }
    .wrap { width: 100%; max-width: 980px; display: flex; flex-direction: column; gap: 18px; }
    .panel { background: #FFF; border: 1.8px solid #A8C5E8; border-radius: 14px; padding: 18px 20px; }
    h1 { margin: 0 0 6px; font-size: 21px; color: #2C435E; }
    p.sub { margin: 0 0 12px; font-size: 14px; color: #526982; }
    .row { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }
    input[type="url"] { flex: 1; min-width: 280px; padding: 10px 14px; font-size: 15px; border: 2px solid #77A1D5; border-radius: 10px; }
    button { border: none; border-radius: 9px; padding: 10px 16px; font-family: 'Roboto', sans-serif; font-size: 13.5px; font-weight: 700; cursor: pointer; }
    .btn-blue { background: #2563EB; color: #FFF; }
    .btn-blue:hover { background: #1D4ED8; }
    .btn-soft { background: #E9F2FC; color: #2C435E; border: 1.5px solid #77A1D5; }
    .card { background: #FFF; border: 1.5px dashed #77A1D5; border-radius: 14px; padding: 14px; display: flex; flex-direction: column; gap: 10px; }
    .card-top { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; }
    .card-top strong { color: #2C435E; font-size: 15px; }
    .stage svg { width: 100%; height: auto; display: block; }
  </style>
</head>
<body>
  <div class="wrap">
    <div class="panel">
      <h1>Final Roboto Poster Graphics (v3 — 24 pt Bold Headings · Zero Legends · Zero Duplication)</h1>
      <p class="sub">Paste your claimed permanent <strong>Netlify URL</strong> below to lock your live QR code, test-scan with your phone, then download all 3 font-locked <strong>300-DPI PNGs</strong> for Canva.</p>
      <div class="row">
        <input id="qrUrl" type="url" value="https://cvd-pgx-audit.netlify.app" oninput="updateQr()" placeholder="https://your-claimed-site.netlify.app" />
        <button class="btn-blue" onclick="downloadAllPng()">Download All 3 PNGs (300 DPI)</button>
      </div>
    </div>

    <div class="card">
      <div class="card-top">
        <strong>1. Central Column (32.03 × 52.03 cm · 3783 × 6146 px @ 300 DPI)</strong>
        <div class="row">
          <button class="btn-blue" onclick="exportPng('ccWrap', 3783, 6146, 'central_column_v3_roboto_300dpi.png')">Download 300-DPI PNG</button>
          <button class="btn-soft" onclick="exportSvg('ccWrap', 'central_column_v3_roboto.svg')">Download SVG</button>
        </div>
      </div>
      <div class="stage" id="ccWrap">__SVG_CC__</div>
    </div>

    <div class="card">
      <div class="card-top">
        <strong>2. Bottom-Center Workflow &amp; Live QR Strip (32.03 × 11.82 cm · 3783 × 1396 px @ 300 DPI)</strong>
        <div class="row">
          <button class="btn-blue" onclick="exportPng('qrWrap', 3783, 1396, 'bottom_workflow_qr_v3_roboto_300dpi.png')">Download 300-DPI PNG</button>
          <button class="btn-soft" onclick="exportSvg('qrWrap', 'bottom_workflow_qr_v3_roboto.svg')">Download SVG</button>
        </div>
      </div>
      <div class="stage" id="qrWrap">__SVG_QR__</div>
    </div>

    <div class="card">
      <div class="card-top">
        <strong>3. Right-Column Gap Analysis Strip (32.53 × 11.89 cm · 3842 × 1404 px @ 300 DPI)</strong>
        <div class="row">
          <button class="btn-blue" onclick="exportPng('gapWrap', 3842, 1404, 'gap_analysis_strip_v3_roboto_300dpi.png')">Download 300-DPI PNG</button>
          <button class="btn-soft" onclick="exportSvg('gapWrap', 'gap_analysis_strip_v3_roboto.svg')">Download SVG</button>
        </div>
      </div>
      <div class="stage" id="gapWrap">__SVG_GAP__</div>
    </div>
  </div>

  <script>
    __QR_JS__

    function updateQr() {
      const raw = document.getElementById('qrUrl').value.trim();
      if (!/^https?:\\/\\//i.test(raw)) return;
      try {
        const mat = makeQrMatrix(raw);
        const d = qrMatrixToPath(mat, 655.0, 68.0, 168.0, 4);
        document.getElementById('qr-matrix-path').setAttribute('d', d);
      } catch (e) { console.error(e); }
    }

    function exportSvg(wrapId, fname) {
      const xml = new XMLSerializer().serializeToString(document.querySelector('#' + wrapId + ' svg'));
      const a = document.createElement('a');
      a.download = fname;
      a.href = URL.createObjectURL(new Blob([xml], { type: 'image/svg+xml;charset=utf-8' }));
      a.click();
    }

    function exportPng(wrapId, w, h, fname) {
      const xml = new XMLSerializer().serializeToString(document.querySelector('#' + wrapId + ' svg'));
      const img = new Image();
      img.onload = () => {
        const c = document.createElement('canvas');
        c.width = w; c.height = h;
        const ctx = c.getContext('2d');
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);
        ctx.drawImage(img, 0, 0, w, h);
        const a = document.createElement('a');
        a.download = fname;
        a.href = c.toDataURL('image/png');
        a.click();
      };
      img.src = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(xml)));
    }

    function downloadAllPng() {
      exportPng('ccWrap', 3783, 6146, 'central_column_v3_roboto_300dpi.png');
      setTimeout(() => exportPng('qrWrap', 3783, 1396, 'bottom_workflow_qr_v3_roboto_300dpi.png'), 500);
      setTimeout(() => exportPng('gapWrap', 3842, 1404, 'gap_analysis_strip_v3_roboto_300dpi.png'), 1000);
    }

    updateQr();
  </script>
</body>
</html>
"""

html_out = (
    HTML_TEMPLATE
    .replace("__SVG_CC__", svg_cc_emb)
    .replace("__SVG_QR__", svg_qr_emb)
    .replace("__SVG_GAP__", svg_gap_emb)
    .replace("__QR_JS__", QR_JS)
)

html_path = os.path.join(OUT_DIR, "export_final_roboto_v3.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_out)

print(f"[SUCCESS] Ready -> {html_path}")
