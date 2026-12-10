#!/usr/bin/env python3
"""
scripts/ext09c_generate_method_icons_v2.py
Generates 6 original, publication-grade (BioRender / Nature-style) SVG vector
graphics for the Materials & Methods section of the 1m x 1m Aavishkar poster,
matched to a Dark-Teal / Mist-Teal Canva layout.
Uses pure vector gradients (no SVG <filter> tags) for 100% Canva compatibility,
plus an offline HTML previewer with 1-click 1680x880 transparent PNG export.
"""

import os
import math
import html

OUT_DIR = "results/extension/poster_assets/method_icons_v2"
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Arial, sans-serif"

def svg_wrap(uid, defs_extra, body, w=420, h=220):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
        f'  <defs>\n'
        f'    <marker id="{uid}_arr_dark" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1.2 L 9.5 5 L 0 8.8 z" fill="#0B3D3E"/>\n'
        f'    </marker>\n'
        f'    <marker id="{uid}_arr_crim" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1.2 L 9.5 5 L 0 8.8 z" fill="#BE123C"/>\n'
        f'    </marker>\n'
        f'    <linearGradient id="{uid}_g_dark" x1="0" y1="0" x2="0" y2="1">\n'
        f'      <stop offset="0%" stop-color="#135D5E"/><stop offset="100%" stop-color="#083233"/>\n'
        f'    </linearGradient>\n'
        f'    <linearGradient id="{uid}_g_teal" x1="0" y1="0" x2="0" y2="1">\n'
        f'      <stop offset="0%" stop-color="#14B8A6"/><stop offset="100%" stop-color="#0F766E"/>\n'
        f'    </linearGradient>\n'
        f'    <linearGradient id="{uid}_g_crim" x1="0" y1="0" x2="0" y2="1">\n'
        f'      <stop offset="0%" stop-color="#E11D48"/><stop offset="100%" stop-color="#9F1239"/>\n'
        f'    </linearGradient>\n'
        f'    <linearGradient id="{uid}_g_cyl" x1="0" y1="0" x2="0" y2="1">\n'
        f'      <stop offset="0%" stop-color="#94A3B8"/>\n'
        f'      <stop offset="28%" stop-color="#F8FAFC"/>\n'
        f'      <stop offset="65%" stop-color="#CBD5E1"/>\n'
        f'      <stop offset="100%" stop-color="#64748B"/>\n'
        f'    </linearGradient>\n'
        f'{defs_extra}\n'
        f'  </defs>\n'
        f'{body}\n'
        f'</svg>\n'
    )

def txt(x, y, s, size=10, weight=700, fill="#0F172A", anchor="middle", style="normal", family=FONT):
    return (
        f'  <text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{family}" '
        f'font-size="{size}" font-weight="{weight}" font-style="{style}" fill="{fill}">{s}</text>'
    )

def shadow_rect(x, y, w, h, rx=10, fill="#FFFFFF", stroke="#CBD5E1", sw=1.2):
    return (
        f'  <rect x="{x+2}" y="{y+3}" width="{w}" height="{h}" rx="{rx}" fill="#0F172A" opacity="0.06"/>\n'
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    )

# =========================================================================
# 01. COHORT FILTERING — Constellation Hub + EUR Comparator Matrix
# =========================================================================
def build_icon_01():
    u = "i1"
    defs = f'''    <radialGradient id="{u}_halo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#5EEAD4" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#5EEAD4" stop-opacity="0.0"/>
    </radialGradient>'''

    parts = [
        # Top subtle dataset banner
        f'  <rect x="78" y="6" width="264" height="20" rx="10" fill="#0B3D3E"/>',
        txt(210, 19.5, "1000 Genomes 30× GRCh38 · 992 Unrelated Genomes", size=9.5, weight=700, fill="#FFFFFF"),

        # Left SAS constellation panel
        shadow_rect(10, 34, 240, 178, rx=12, fill="#F8FDFC", stroke="#A7DDD6", sw=1.4),
        txt(130, 50, "UNPOOLED SOUTH ASIAN COHORTS", size=9.2, weight=800, fill="#0B3D3E"),
        f'  <circle cx="130" cy="126" r="72" fill="url(#{u}_halo)"/>',
        f'  <circle cx="130" cy="126" r="56" fill="none" stroke="#99D5CE" stroke-width="1.2" stroke-dasharray="4 3"/>',
    ]

    # 5 SAS regional nodes around central SAS hub
    cx, cy, R = 130, 126, 56
    nodes = [
        ("GIH", "103", -90,  "#0F766E"),
        ("ITU", "102", -18,  "#0D9488"),
        ("PJL", "96",   54,  "#115E59"),
        ("BEB", "86",  126,  "#14B8A6"),
        ("STU", "102", 198,  "#0B3D3E"),
    ]
    for code, cnt, deg, col in nodes:
        rad = math.radians(deg)
        nx = cx + R * math.cos(rad)
        ny = cy + R * math.sin(rad)
        parts.append(f'  <line x1="{cx}" y1="{cy}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="#5EEAD4" stroke-width="2.0" opacity="0.8"/>')

    # Central SAS hub
    parts += [
        f'  <circle cx="{cx}" cy="{cy}" r="24" fill="url(#{u}_g_dark)" stroke="#FFFFFF" stroke-width="2.2"/>',
        txt(cx, cy - 2, "SAS", size=11, weight=800, fill="#FFFFFF"),
        txt(cx, cy + 11, "n = 489", size=8.5, weight=700, fill="#99F6E4"),
    ]

    for code, cnt, deg, col in nodes:
        rad = math.radians(deg)
        nx = cx + R * math.cos(rad)
        ny = cy + R * math.sin(rad)
        parts += [
            f'  <circle cx="{nx+1.5:.1f}" cy="{ny+2:.1f}" r="18.5" fill="#0F172A" opacity="0.09"/>',
            f'  <circle cx="{nx:.1f}" cy="{ny:.1f}" r="18.5" fill="#FFFFFF" stroke="{col}" stroke-width="2.4"/>',
            txt(f"{nx:.1f}", f"{ny-1:.1f}", code, size=9.5, weight=800, fill="#0F172A"),
            txt(f"{nx:.1f}", f"{ny+9.5:.1f}", f"n={cnt}", size=7.8, weight=600, fill="#475569"),
        ]

    # Center "vs" connector badge
    parts += [
        f'  <line x1="252" y1="123" x2="270" y2="123" stroke="#94A3B8" stroke-width="1.6"/>',
        f'  <circle cx="261" cy="123" r="11" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.4"/>',
        txt(261, 126.5, "vs", size=9, weight=800, fill="#475569"),
    ]

    # Right EUR comparator panel
    parts += [
        shadow_rect(272, 34, 138, 178, rx=12, fill="#F8FAFC", stroke="#CBD5E1", sw=1.4),
        txt(341, 50, "EUR COMPARATOR", size=9.2, weight=800, fill="#334155"),
        f'  <rect x="296" y="58" width="90" height="22" rx="11" fill="#334155"/>',
        txt(341, 72.5, "n = 503", size=10.5, weight=800, fill="#FFFFFF"),
    ]
    # Clean proportional dot matrix representing 5 European cohorts
    eur_labels = ["CEU", "FIN", "GBR", "IBS", "TSI"]
    for r, elab in enumerate(eur_labels):
        yy = 98 + r * 20
        parts.append(txt(293, yy + 3.5, elab, size=8.5, weight=800, fill="#475569", anchor="middle"))
        for c in range(7):
            xx = 314 + c * 13.5
            shade = "#475569" if (r + c) % 2 == 0 else "#64748B"
            parts.append(f'  <circle cx="{xx:.1f}" cy="{yy}" r="3.8" fill="{shade}" opacity="0.88"/>')
    parts.append(txt(341, 200, "5 European Reference Cohorts", size=8, weight=600, fill="#64748B"))

    return svg_wrap(u, defs, "\n".join(parts))

# =========================================================================
# 02. DATA COMPLETENESS AUDIT — Chevron Flow + Sequencing Read Pileup
# =========================================================================
def build_icon_02():
    u = "i2"
    defs = f'''    <pattern id="{u}_hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="8" stroke="#FDA4AF" stroke-width="2" opacity="0.55"/>
    </pattern>'''

    parts = [
        # Top 3-stage chevron workflow (inspired by publication pipeline style)
        f'  <polygon points="14,10 132,10 144,24 132,38 14,38" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1.2"/>',
        txt(76, 27.5, "1. Variant-Only VCF", size=9.5, weight=800, fill="#334155"),

        f'  <polygon points="140,10 268,10 280,24 268,38 140,38 152,24" fill="url(#{u}_g_teal)"/>',
        txt(212, 27.5, "2. GRCh38 Strict Mask", size=9.5, weight=800, fill="#FFFFFF"),

        f'  <polygon points="276,10 398,10 408,24 398,38 276,38 288,24" fill="url(#{u}_g_dark)"/>',
        txt(344, 27.5, "3. Mode 2 Verified", size=9.5, weight=800, fill="#FFFFFF"),

        # Main sequencing alignment container
        shadow_rect(14, 48, 392, 114, rx=11, fill="#FFFFFF", stroke="#CBD5E1", sw=1.3),

        # Accessible region tint (Left) vs Repetitive dropout region (Right)
        f'  <rect x="20" y="54" width="268" height="102" rx="7" fill="#F0FDFA" stroke="#99D5CE" stroke-width="1"/>',
        txt(154, 67, "INSIDE STRICT MASK · HIGH MAPPABILITY (30 SITES)", size=8.3, weight=800, fill="#0B3D3E"),

        f'  <rect x="294" y="54" width="106" height="102" rx="7" fill="url(#{u}_hatch)" stroke="#FB7185" stroke-width="1.2" stroke-dasharray="4 2"/>',
        txt(347, 67, "OUTSIDE MASK (4)", size=8.3, weight=800, fill="#BE123C"),
    ]

    # Realistic IGV-style stacked short sequencing reads in accessible zone
    read_rows = [
        [(28, 62), (96, 70), (172, 58), (236, 44)],
        [(36, 74), (116, 60), (182, 74), (260, 22)],
        [(26, 48), (80, 78), (164, 64), (234, 48)],
        [(44, 68), (118, 72), (196, 68)],
    ]
    for ri, row in enumerate(read_rows):
        ry = 75 + ri * 11
        for rx, rw in row:
            col = "#0D9488" if ri % 2 == 0 else "#2DD4BF"
            parts.append(f'  <rect x="{rx}" y="{ry}" width="{rw}" height="7" rx="3.5" fill="{col}" opacity="0.82"/>')

    # Broken/faded low-confidence reads in repetitive zone
    for ri, (rx, rw) in enumerate([(304, 24), (356, 26), (318, 22)]):
        ry = 78 + ri * 14
        parts.append(f'  <rect x="{rx}" y="{ry}" width="{rw}" height="6" rx="3" fill="#FDA4AF" stroke="#BE123C" stroke-width="0.8" stroke-dasharray="2 2"/>')

    # Shaded 3D cylindrical reference genome bar across the bottom of the pileup
    parts += [
        f'  <rect x="26" y="126" width="368" height="14" rx="7" fill="url(#{u}_g_cyl)" stroke="#64748B" stroke-width="1"/>',
    ]
    # 30 teal ticks inside accessible mask
    for k in range(30):
        tx = 32 + k * (248.0 / 29.0)
        parts.append(f'  <line x1="{tx:.1f}" y1="122" x2="{tx:.1f}" y2="144" stroke="#0F766E" stroke-width="2.1" stroke-linecap="round"/>')

    # 4 crimson flags outside mask
    for k in range(4):
        tx = 310 + k * 23
        parts.append(f'  <line x1="{tx}" y1="118" x2="{tx}" y2="146" stroke="#BE123C" stroke-width="3.2" stroke-linecap="round"/>')
        parts.append(f'  <circle cx="{tx}" cy="116" r="3.5" fill="#BE123C"/>')

    # Bottom clean status callout pills
    parts += [
        f'  <rect x="20" y="172" width="268" height="36" rx="9" fill="url(#{u}_g_dark)"/>',
        txt(154, 187.5, "30 Accessible Sites → Reference-Filled (0|0)", size=10, weight=800, fill="#FFFFFF"),
        txt(154, 200.5, "Zero alternate calls across 992 genomes · Restores SLCO1B1 to 98.2%", size=7.8, weight=600, fill="#99F6E4"),

        f'  <rect x="294" y="172" width="106" height="36" rx="9" fill="url(#{u}_g_crim)"/>',
        txt(347, 187.5, "4 Sites → ./.", size=10.5, weight=800, fill="#FFFFFF"),
        txt(347, 200.5, "Retained No-Call", size=8, weight=600, fill="#FFE4E6"),
    ]
    return svg_wrap(u, defs, "\n".join(parts))

# =========================================================================
# 03. PHARMACOGENOMIC ANNOTATION — Publication PharmCAT Architecture
# =========================================================================
def build_icon_03():
    u = "i3"
    defs = f'''    <linearGradient id="{u}_g_amb" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FEF3C7"/><stop offset="100%" stop-color="#FDE68A"/>
    </linearGradient>'''

    parts = [
        # Left top card: VCF Input
        shadow_rect(12, 22, 118, 76, rx=10, fill="#FFFFFF", stroke="#F59E0B", sw=1.4),
        f'  <path d="M 12 32 Q 12 22 22 22 L 120 22 Q 130 22 130 32 L 130 44 L 12 44 Z" fill="url(#{u}_g_amb)"/>',
        txt(71, 36.5, "GENOMIC INPUT", size=8.5, weight=800, fill="#92400E"),
        txt(71, 61, "Mode 2 Phased VCF", size=9.8, weight=800, fill="#0F172A"),
        f'  <rect x="24" y="70" width="94" height="19" rx="5" fill="#F1F5F9"/>',
        txt(71, 82.5, "0|1 · 1|0 · 0|0 · ./.", size=8.5, weight=700, fill="#0F766E", family="monospace"),

        # Left bottom card: Knowledgebase
        shadow_rect(12, 122, 118, 76, rx=10, fill="#FFFFFF", stroke="#94A3B8", sw=1.4),
        f'  <path d="M 12 132 Q 12 122 22 122 L 120 122 Q 130 122 130 132 L 130 144 L 12 144 Z" fill="#E2E8F0"/>',
        txt(71, 136.5, "ALLELE DEFINITIONS", size=8.5, weight=800, fill="#334155"),
        txt(71, 161, "PharmVar & CPIC", size=9.8, weight=800, fill="#0F172A"),
        txt(71, 176, "CYP2C19 · SLCO1B1", size=8.2, weight=600, fill="#475569", style="italic"),
        txt(71, 188, "ABCG2 (2022 Rules)", size=8.2, weight=600, fill="#475569", style="italic"),

        # Curved smooth Bezier connectors into PharmCAT
        f'  <path d="M 130 60 C 150 60, 146 96, 162 98" fill="none" stroke="#0B3D3E" stroke-width="2.2" marker-end="url(#{u}_arr_dark)"/>',
        f'  <path d="M 130 160 C 150 160, 146 124, 162 122" fill="none" stroke="#0B3D3E" stroke-width="2.2" marker-end="url(#{u}_arr_dark)"/>',

        # Center Engine: PharmCAT v3.4.0
        f'  <rect x="169" y="51" width="96" height="122" rx="14" fill="#0F172A" opacity="0.12"/>',
        f'  <rect x="166" y="48" width="96" height="122" rx="14" fill="url(#{u}_g_dark)"/>',
        # Mini stylized DNA helix emblem at top of PharmCAT card
        f'  <path d="M 196 66 Q 205 58 214 66 T 232 66" fill="none" stroke="#5EEAD4" stroke-width="2.2"/>',
        f'  <path d="M 196 66 Q 205 74 214 66 T 232 66" fill="none" stroke="#99F6E4" stroke-width="1.6" opacity="0.7"/>',
        txt(214, 96, "PharmCAT", size=13.5, weight=800, fill="#FFFFFF"),
        f'  <rect x="184" y="105" width="60" height="20" rx="10" fill="url(#{u}_g_teal)"/>',
        txt(214, 118.5, "v3.4.0", size=10, weight=800, fill="#FFFFFF"),
        txt(214, 142, "Named Allele", size=8.2, weight=600, fill="#CCFBF1"),
        txt(214, 154, "Matcher + Phenotyper", size=8.2, weight=600, fill="#CCFBF1"),

        # Curved smooth Bezier connectors out of PharmCAT
        f'  <path d="M 262 96 C 280 96, 276 60, 294 60" fill="none" stroke="#0B3D3E" stroke-width="2.2" marker-end="url(#{u}_arr_dark)"/>',
        f'  <path d="M 262 124 C 280 124, 276 160, 294 160" fill="none" stroke="#0B3D3E" stroke-width="2.2" marker-end="url(#{u}_arr_dark)"/>',

        # Right top card: Star-Allele Diplotypes
        shadow_rect(298, 22, 110, 76, rx=10, fill="#F8FDFC", stroke="#0D9488", sw=1.5),
        f'  <rect x="298" y="22" width="7" height="76" rx="3.5" fill="#0D9488"/>',
        txt(356, 39, "STAR ALLELES", size=8.5, weight=800, fill="#0F766E"),
        txt(356, 61, "*1/*2 · *1/*15", size=12.5, weight=800, fill="#0F172A"),
        txt(356, 78, "Unambiguous Calls", size=8.2, weight=600, fill="#475569"),
        txt(356, 90, "Mode 1 vs Mode 2", size=8.2, weight=600, fill="#0D9488"),

        # Right bottom card: CPIC 2022 Guidance
        shadow_rect(298, 122, 110, 76, rx=10, fill="#FFF8F9", stroke="#BE123C", sw=1.5),
        f'  <rect x="298" y="122" width="7" height="76" rx="3.5" fill="#BE123C"/>',
        f'  <rect x="320" y="130" width="72" height="19" rx="9.5" fill="url(#{u}_g_crim)"/>',
        txt(356, 143, "CPIC 2022", size=9.2, weight=800, fill="#FFFFFF"),
        txt(356, 166, "Dose-Stratified", size=9.5, weight=800, fill="#0F172A"),
        txt(356, 180, "Phenotype & Alerts", size=8.5, weight=600, fill="#881337"),
    ]
    return svg_wrap(u, defs, "\n".join(parts))

# =========================================================================
# 04. DOSE-STRATIFIED ANALYSIS — 3D Glossy Capsule + Journal Dual-Bar Chart
# =========================================================================
def build_icon_04():
    u = "i4"
    defs = f'''    <linearGradient id="{u}_cap_teal" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#2DD4BF"/>
      <stop offset="35%" stop-color="#0F766E"/>
      <stop offset="100%" stop-color="#062C2D"/>
    </linearGradient>
    <linearGradient id="{u}_cap_wht" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="55%" stop-color="#E2E8F0"/>
      <stop offset="100%" stop-color="#94A3B8"/>
    </linearGradient>
    <linearGradient id="{u}_bar_gr" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#94A3B8"/><stop offset="100%" stop-color="#64748B"/>
    </linearGradient>'''

    parts = [
        # Left card: Glossy 3D Capsule
        shadow_rect(12, 16, 144, 188, rx=12, fill="#F8FDFC", stroke="#A7DDD6", sw=1.4),
        # Soft ground shadow under capsule
        f'  <ellipse cx="84" cy="122" rx="44" ry="8" fill="#0B3D3E" opacity="0.14"/>',
        f'  <g transform="translate(84, 82) rotate(-28)">',
        f'    <path d="M 0 -20 L 28 -20 A 20 20 0 0 1 28 20 L 0 20 Z" fill="url(#{u}_cap_teal)"/>',
        f'    <path d="M -28 -20 L 0 -20 L 0 20 L -28 20 A 20 20 0 0 1 -28 -20 Z" fill="url(#{u}_cap_wht)"/>',
        f'    <rect x="-48" y="-20" width="96" height="40" rx="20" fill="none" stroke="#0B3D3E" stroke-width="1.6"/>',
        f'    <line x1="0" y1="-20" x2="0" y2="20" stroke="#0B3D3E" stroke-width="1.4" opacity="0.6"/>',
        # Specular glass highlight
        f'    <rect x="-34" y="-13" width="66" height="6" rx="3" fill="#FFFFFF" opacity="0.55"/>',
        f'  </g>',
        txt(84, 152, "Same SAS Genomes", size=10.5, weight=800, fill="#0B3D3E"),
        txt(84, 168, "Clopidogrel + Atorvastatin", size=8.6, weight=700, fill="#334155"),
        txt(84, 182, "N = 431 Phenotype-Callable", size=8.0, weight=600, fill="#64748B"),

        # Right card: Publication-grade Dose Bar Chart
        shadow_rect(170, 16, 238, 188, rx=12, fill="#FFFFFF", stroke="#CBD5E1", sw=1.4),
        txt(289, 34, "DUAL-THERAPY ALERT RATE (SAS)", size=9.0, weight=800, fill="#0B3D3E"),

        # Subtle y-axis gridlines (0%, 2.5%, 5.0%, 7.5%)
        f'  <line x1="204" y1="162" x2="390" y2="162" stroke="#64748B" stroke-width="1.4"/>',
        f'  <line x1="204" y1="162" x2="204" y2="48" stroke="#64748B" stroke-width="1.4"/>',
        f'  <line x1="204" y1="126" x2="390" y2="126" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3 3"/>',
        f'  <line x1="204" y1="90"  x2="390" y2="90"  stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3 3"/>',
        f'  <line x1="204" y1="54"  x2="390" y2="54"  stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3 3"/>',
        txt(198, 165, "0%", size=8, weight=600, fill="#64748B", anchor="end"),
        txt(198, 129, "2.5%", size=8, weight=600, fill="#64748B", anchor="end"),
        txt(198, 93,  "5%", size=8, weight=600, fill="#64748B", anchor="end"),
        txt(198, 57,  "7.5%", size=8, weight=600, fill="#64748B", anchor="end"),

        # 40 mg Bar (0.46% -> ~7px tall) + Wilson CI whisker
        f'  <rect x="228" y="153" width="46" height="9" rx="3" fill="url(#{u}_bar_gr)"/>',
        f'  <line x1="251" y1="138" x2="251" y2="160" stroke="#334155" stroke-width="1.3"/>',
        f'  <line x1="245" y1="138" x2="257" y2="138" stroke="#334155" stroke-width="1.3"/>',
        txt(251, 132, "0.46%", size=10.5, weight=800, fill="#475569"),
        txt(251, 178, "40 mg", size=10.5, weight=800, fill="#334155"),
        txt(251, 191, "(2 / 431)", size=8, weight=600, fill="#64748B"),

        # 80 mg Bar (4.87% -> ~70px tall) + Wilson CI whisker (3.21-7.33%)
        f'  <rect x="322" y="92" width="46" height="70" rx="5" fill="url(#{u}_g_crim)"/>',
        f'  <line x1="345" y1="57" x2="345" y2="116" stroke="#881337" stroke-width="1.6"/>',
        f'  <line x1="338" y1="57" x2="352" y2="57" stroke="#881337" stroke-width="1.6"/>',
        f'  <line x1="338" y1="116" x2="352" y2="116" stroke="#881337" stroke-width="1.6"/>',
        txt(345, 51, "4.87%", size=11.5, weight=800, fill="#BE123C"),
        txt(345, 178, "80 mg", size=10.5, weight=800, fill="#BE123C"),
        txt(345, 191, "(21 / 431)", size=8, weight=600, fill="#881337"),

        # Curved 10.6x jump arrow + pill
        f'  <path d="M 255 118 Q 272 78 316 86" fill="none" stroke="#BE123C" stroke-width="2.2" marker-end="url(#{u}_arr_crim)"/>',
        f'  <rect x="214" y="64" width="84" height="34" rx="8" fill="#FFF1F2" stroke="#FDA4AF" stroke-width="1.3"/>',
        txt(256, 79, "10.6× Jump", size=11, weight=800, fill="#BE123C"),
        txt(256, 92, "OR 10.99 · p=5.4e-5", size=7.6, weight=700, fill="#881337"),
    ]
    return svg_wrap(u, defs, "\n".join(parts))

# =========================================================================
# 05. COMPRESSION & LOCO — Shaded 3D Funnel + Journal Frontier Curve
# =========================================================================
def build_icon_05():
    u = "i5"
    defs = f'''    <linearGradient id="{u}_f1" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#99D5CE"/><stop offset="50%" stop-color="#CCFBF1"/><stop offset="100%" stop-color="#5EEAD4"/>
    </linearGradient>
    <linearGradient id="{u}_f2" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F766E"/><stop offset="50%" stop-color="#14B8A6"/><stop offset="100%" stop-color="#0D9488"/>
    </linearGradient>
    <linearGradient id="{u}_area" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0D9488" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#0D9488" stop-opacity="0.02"/>
    </linearGradient>'''

    parts = [
        # Left card: Shaded 3D Compression Funnel
        shadow_rect(12, 14, 186, 192, rx=12, fill="#F8FDFC", stroke="#A7DDD6", sw=1.4),
        txt(105, 31, "MAX–MIN COMPRESSION", size=9.0, weight=800, fill="#0B3D3E"),

        # Stage 1 trapezoid + 3D top rim
        f'  <polygon points="24,44 186,44 156,82 54,82" fill="url(#{u}_f1)" stroke="#0F766E" stroke-width="1.3"/>',
        f'  <ellipse cx="105" cy="44" rx="81" ry="6" fill="#E6FFFA" stroke="#0F766E" stroke-width="1.2"/>',
        txt(105, 67, "71 Core Gene Sites", size=10.5, weight=800, fill="#0B3D3E"),

        # Stage 2 trapezoid
        f'  <polygon points="56,90 154,90 134,128 76,128" fill="url(#{u}_f2)" stroke="#0B3D3E" stroke-width="1.3"/>',
        txt(105, 113, "17 SAS Sites", size=10.2, weight=800, fill="#FFFFFF"),

        # Stage 3 output capsule
        f'  <rect x="52" y="138" width="106" height="40" rx="10" fill="url(#{u}_g_dark)"/>',
        txt(105, 155, "4 Markers", size=12, weight=800, fill="#FFFFFF"),
        txt(105, 169, "20% Fewer · Parity", size=8.3, weight=700, fill="#99F6E4"),
        txt(105, 195, "CYP2C19 *2,*3 · SLCO1B1 *5 · ABCG2", size=7.2, weight=700, fill="#475569"),

        # Right card: Mini Publication Frontier Plot + LOCO Badge
        shadow_rect(210, 14, 198, 192, rx=12, fill="#FFFFFF", stroke="#CBD5E1", sw=1.4),
        txt(309, 31, "ACTIONABILITY FRONTIER (SAS)", size=8.8, weight=800, fill="#0B3D3E"),

        # Plot axes (x=242..392, y=156..54)
        f'  <line x1="242" y1="156" x2="394" y2="156" stroke="#64748B" stroke-width="1.3"/>',
        f'  <line x1="242" y1="156" x2="242" y2="54" stroke="#64748B" stroke-width="1.3"/>',
        f'  <line x1="242" y1="122" x2="394" y2="122" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3 3"/>',
        f'  <line x1="242" y1="88"  x2="394" y2="88"  stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3 3"/>',
        txt(237, 159, "40%", size=7.6, weight=600, fill="#64748B", anchor="end"),
        txt(237, 125, "60%", size=7.6, weight=600, fill="#64748B", anchor="end"),
        txt(237, 91,  "80%", size=7.6, weight=600, fill="#64748B", anchor="end"),

        # Dashed 5-marker clinical baseline (80.98% -> y=84)
        f'  <line x1="242" y1="84" x2="394" y2="84" stroke="#BE123C" stroke-width="1.6" stroke-dasharray="5 3"/>',
        txt(392, 78, "5-Marker Baseline (80.98%)", size=7.5, weight=700, fill="#BE123C", anchor="end"),

        # Frontier filled area + curve (k=1..5: approx 55%, 74%, 79%, 80.9%, 80.9%)
        f'  <polygon points="256,156 256,130 288,97 320,89 352,85 384,85 384,156" fill="url(#{u}_area)"/>',
        f'  <polyline points="256,130 288,97 320,89 352,85 384,85" fill="none" stroke="#0F766E" stroke-width="2.6" stroke-linejoin="round"/>',
    ]
    pts = [(256, 130, "k1"), (288, 97, "k2"), (320, 89, "k3"), (352, 85, "k4"), (384, 85, "k5")]
    for px, py, klbl in pts:
        is_k4 = (klbl == "k4")
        if is_k4:
            parts.append(f'  <circle cx="{px}" cy="{py}" r="8.5" fill="#0D9488" opacity="0.22"/>')
            parts.append(f'  <circle cx="{px}" cy="{py}" r="4.8" fill="#0B3D3E" stroke="#FFFFFF" stroke-width="1.6"/>')
            parts.append(txt(px, 169, "k=4", size=8.5, weight=800, fill="#0B3D3E"))
        else:
            parts.append(f'  <circle cx="{px}" cy="{py}" r="3.4" fill="#0D9488" stroke="#FFFFFF" stroke-width="1.2"/>')
            parts.append(txt(px, 169, klbl, size=7.8, weight=600, fill="#64748B"))

    # Bottom LOCO badge inside right card
    parts += [
        f'  <rect x="224" y="177" width="170" height="22" rx="11" fill="#F0FDFA" stroke="#0D9488" stroke-width="1.2"/>',
        txt(309, 191.5, "Leak-Free 5-Fold LOCO · J = 0.87", size=8.6, weight=800, fill="#0B3D3E"),
    ]
    return svg_wrap(u, defs, "\n".join(parts))

# =========================================================================
# 06. PHASE SENSITIVITY — 3D Cylindrical Chromosomes + Twisted DNA Ends
# =========================================================================
def draw_dna_end(x0, y0, width=28, amp=7.5, freq=1.5):
    """Generates clean sinusoidal double-helix ribbon ends with base rungs."""
    steps = 20
    p1, p2, rungs = [], [], []
    for i in range(steps + 1):
        t = i / steps
        x = x0 + t * width
        ang = t * math.pi * 2 * freq
        y1 = y0 + math.sin(ang) * amp
        y2 = y0 - math.sin(ang) * amp
        p1.append(f"{x:.1f},{y1:.1f}")
        p2.append(f"{x:.1f},{y2:.1f}")
        if i in (3, 7, 11, 15, 18):
            rungs.append(f'  <line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" stroke="#94A3B8" stroke-width="1.1"/>')
    out = "\n".join(rungs) + "\n"
    out += f'  <polyline points="{" ".join(p1)}" fill="none" stroke="#475569" stroke-width="1.8" stroke-linecap="round"/>\n'
    out += f'  <polyline points="{" ".join(p2)}" fill="none" stroke="#0F766E" stroke-width="1.8" stroke-linecap="round"/>'
    return out

def draw_cyl_chrom(uid, x_start, x_end, y_mid, h_label, bands):
    """Draws a publication-style 3D cylindrical chromosome flanked by DNA helix ends."""
    out = [
        txt(x_start - 36, y_mid + 3.5, h_label, size=8.8, weight=800, fill="#334155", anchor="end"),
        draw_dna_end(x_start - 30, y_mid, width=28, amp=7.0, freq=1.25),
        draw_dna_end(x_end + 2, y_mid, width=28, amp=7.0, freq=1.25),
        f'  <rect x="{x_start}" y="{y_mid - 7}" width="{x_end - x_start}" height="14" rx="3" fill="url(#{uid}_g_cyl)" stroke="#64748B" stroke-width="1"/>',
    ]
    for bx, col, label_top in bands:
        out.append(f'  <rect x="{bx - 4}" y="{y_mid - 7.5}" width="8" height="15" rx="2" fill="{col}"/>')
        if label_top:
            out.append(txt(bx, y_mid - 11.5, label_top, size=8.2, weight=800, fill=col))
    return "\n".join(out)

def build_icon_06():
    u = "i6"
    parts = [
        # Top box: PHASED (|)
        shadow_rect(12, 8, 396, 82, rx=10, fill="#F8FDFC", stroke="#99D5CE", sw=1.4),
        f'  <rect x="20" y="14" width="96" height="17" rx="8.5" fill="url(#{u}_g_teal)"/>',
        txt(68, 25.5, "PHASED  ( | )", size=8.6, weight=800, fill="#FFFFFF"),
        txt(396, 25.5, "Known trans: *5 / *37 (Decreased Func.)", size=8.5, weight=700, fill="#0F766E", anchor="end"),

        draw_cyl_chrom(u, 80, 344, 48, "H1", [(152, "#0D9488", "G (*37)"), (274, "#94A3B8", "T (ref)")]),
        draw_cyl_chrom(u, 80, 344, 74, "H2", [(152, "#94A3B8", ""),        (274, "#BE123C", "C (*5)")]),

        # Center Transition Pill: | -> /
        f'  <line x1="210" y1="90" x2="210" y2="112" stroke="#D97706" stroke-width="2"/>',
        f'  <rect x="132" y="94" width="156" height="20" rx="10" fill="#D97706"/>',
        txt(210, 107.5, "|  →  /   Strip Haplotype Phase", size=9.0, weight=800, fill="#FFFFFF"),

        # Bottom box: UNPHASED (/)
        shadow_rect(12, 118, 396, 66, rx=10, fill="#FFFDF5", stroke="#F59E0B", sw=1.4),
        f'  <rect x="20" y="124" width="106" height="17" rx="8.5" fill="#B45309"/>',
        txt(73, 135.5, "UNPHASED  ( / )", size=8.6, weight=800, fill="#FFFFFF"),
        txt(396, 135.5, "cis (*1/*15) vs trans (*5/*37) unresolved", size=8.3, weight=700, fill="#92400E", anchor="end"),

        draw_cyl_chrom(u, 80, 344, 152, "H1", [(152, "#0D9488", ""), (274, "#BE123C", "")]),
        draw_cyl_chrom(u, 80, 344, 172, "H2", [(152, "#94A3B8", ""), (274, "#94A3B8", "")]),
        # Translucent phase-uncertainty bracket over both strands
        f'  <rect x="128" y="143" width="170" height="37" rx="7" fill="#FEF3C7" fill-opacity="0.78" stroke="#D97706" stroke-width="1.3" stroke-dasharray="4 2"/>',
        txt(213, 159, "Strand Assignment Masked", size=8.8, weight=800, fill="#92400E"),
        txt(213, 172, "*5/*37  ↔  *1/*15", size=9.2, weight=800, fill="#B45309"),

        # Footer Outcome Bar
        f'  <rect x="28" y="191" width="364" height="23" rx="11.5" fill="url(#{u}_g_dark)"/>',
        txt(210, 206, "CPIC Activity Score = 0.5 (Buffered)  →  0.00% SAS Phenotype Shift", size=9.4, weight=800, fill="#FFFFFF"),
    ]
    return svg_wrap(u, "", "\n".join(parts))

def main():
    icons = [
        ("icon_01_cohort_v2.svg",       "01 | Cohort Filtering",           build_icon_01()),
        ("icon_02_mask_audit_v2.svg",   "02 | Data Completeness Audit",    build_icon_02()),
        ("icon_03_annotation_v2.svg",   "03 | Pharmacogenomic Annotation", build_icon_03()),
        ("icon_04_dose_analysis_v2.svg","04 | Dose-Stratified Analysis",   build_icon_04()),
        ("icon_05_compression_v2.svg",  "05 | Panel Compression & LOCO",   build_icon_05()),
        ("icon_06_phase_test_v2.svg",   "06 | Phase Sensitivity",          build_icon_06()),
    ]

    cards = []
    for fname, title, svg_code in icons:
        out_svg = os.path.join(OUT_DIR, fname)
        with open(out_svg, "w", encoding="utf-8") as f:
            f.write(svg_code)
        print(f"[OK] {out_svg}")
        png_name = fname.replace(".svg", ".png")
        cards.append(f"""
        <div class="card">
          <div class="head"><strong>{html.escape(title)}</strong><code>{fname}</code></div>
          <div class="svg-box" data-png="{png_name}">{svg_code}</div>
          <button class="dl-btn" onclick="downloadOne(this.previousElementSibling.querySelector('svg'), '{png_name}')">
            Download Transparent 4× HD PNG (1680×880)
          </button>
        </div>""")

    preview = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Materials &amp; Methods v2 — Publication Vector Graphics</title>
  <style>
    body {{ font-family: {FONT}; background: #E6F4F1; color: #0F172A; margin: 0; padding: 24px; }}
    .top {{ display: flex; justify-content: space-between; align-items: center; max-width: 1320px; margin-bottom: 18px; flex-wrap: wrap; gap: 12px; }}
    h1 {{ margin: 0 0 4px; color: #0B3D3E; font-size: 20px; }}
    p {{ margin: 0; color: #475569; font-size: 13px; }}
    .all-btn {{ padding: 10px 18px; border: none; border-radius: 8px; background: #BE123C; color: #fff; font-weight: 700; cursor: pointer; font-size: 13px; }}
    .all-btn:hover {{ background: #9F1239; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(410px, 1fr)); gap: 16px; max-width: 1320px; }}
    .card {{ background: #FFFFFF; border: 1.5px solid #99D5CE; border-radius: 12px; padding: 14px; box-shadow: 0 2px 8px rgba(11,61,62,0.06); }}
    .head {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; font-size: 13.5px; color: #0B3D3E; }}
    code {{ font-size: 11px; color: #0F766E; background: #F0FDFA; padding: 2px 7px; border-radius: 5px; }}
    .svg-box {{ display: flex; justify-content: center; background: #FFFFFF; border: 1px dashed #CBD5E1; border-radius: 8px; padding: 6px; }}
    .svg-box svg {{ width: 100%; height: auto; }}
    .dl-btn {{ margin-top: 10px; width: 100%; padding: 8px; border: none; border-radius: 7px; background: #0B3D3E; color: #FFFFFF; font-weight: 700; cursor: pointer; font-size: 12px; }}
    .dl-btn:hover {{ background: #115E59; }}
  </style>
</head>
<body>
  <div class="top">
    <div>
      <h1>Materials &amp; Methods (v2) — Publication-Style Vector Graphics</h1>
      <p>Canva tip: Download the <strong>4× HD Transparent PNGs (1680×880)</strong> so fonts never shift on upload, or drag the <code>.svg</code> files directly.</p>
    </div>
    <button class="all-btn" onclick="downloadAll()">Download All 6 HD PNGs</button>
  </div>
  <div class="grid">{''.join(cards)}</div>
  <script>
    function downloadOne(svgEl, filename) {{
      const xml = new XMLSerializer().serializeToString(svgEl);
      const b64 = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(xml)));
      const img = new Image();
      img.onload = () => {{
        const c = document.createElement('canvas');
        c.width = 1680; c.height = 880;
        const ctx = c.getContext('2d');
        ctx.drawImage(img, 0, 0, c.width, c.height);
        const a = document.createElement('a');
        a.download = filename;
        a.href = c.toDataURL('image/png');
        a.click();
      }};
      img.src = b64;
    }}
    function downloadAll() {{
      const boxes = document.querySelectorAll('.svg-box');
      boxes.forEach((box, idx) => {{
        setTimeout(() => downloadOne(box.querySelector('svg'), box.dataset.png), idx * 350);
      }});
    }}
  </script>
</body>
</html>"""

    prev_path = os.path.join(OUT_DIR, "preview_and_export.html")
    with open(prev_path, "w", encoding="utf-8") as f:
        f.write(preview)
    print(f"[SUCCESS] Preview ready -> {prev_path}")

if __name__ == "__main__":
    main()
