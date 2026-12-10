#!/usr/bin/env python3
"""
scripts/ext09b_generate_method_icons.py
Generates 6 crisp, infinitely scalable SVG vector icons for the
Materials & Methods tiles of the 1m x 1m Aavishkar poster, plus an
offline HTML preview & 4x transparent PNG exporter.
"""

import os
import html

OUT_DIR = "results/extension/poster_assets/method_icons"
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif"

def svg_wrap(body, w=360, h=190):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
        f'  <defs>\n'
        f'    <style>text {{ font-family: {FONT}; }}</style>\n'
        f'    <marker id="arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0B3D3E"/>\n'
        f'    </marker>\n'
        f'    <marker id="arr-crim" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="#BE123C"/>\n'
        f'    </marker>\n'
        f'    <marker id="arr-mid" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0D9488"/>\n'
        f'    </marker>\n'
        f'  </defs>\n'
        f'{body}\n'
        f'</svg>\n'
    )

# -------------------------------------------------------------------------
# 01. COHORT FILTERING: 5 Teal SAS Dot-Clusters vs 1 Slate-Grey EUR Block
# -------------------------------------------------------------------------
def build_icon_01():
    parts = [
        '  <rect x="8" y="10" width="210" height="170" rx="12" fill="#F0FDFA" stroke="#99D5CE" stroke-width="1.6"/>',
        '  <text x="113" y="29" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0B3D3E" letter-spacing="0.4">SOUTH ASIAN (SAS · n = 489)</text>',
        '  <rect x="242" y="10" width="110" height="170" rx="12" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.6"/>',
        '  <text x="297" y="29" text-anchor="middle" font-size="10.5" font-weight="800" fill="#334155" letter-spacing="0.4">EUR (n = 503)</text>',
        '  <line x1="230" y1="20" x2="230" y2="170" stroke="#CBD5E1" stroke-width="1.4" stroke-dasharray="4 3"/>',
        '  <rect x="217" y="83" width="26" height="18" rx="9" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.2"/>',
        '  <text x="230" y="95.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#475569">vs</text>',
    ]
    # 5 SAS regional dot clusters
    clusters = [
        ("GIH", 46, 66, "#0B3D3E"),
        ("ITU", 113, 66, "#0D9488"),
        ("PJL", 180, 66, "#115E59"),
        ("BEB", 79, 130, "#0F766E"),
        ("STU", 147, 130, "#14B8A6"),
    ]
    offsets = [(-11, -9), (0, -11), (11, -9), (-14, 1), (-3, 0), (8, 1), (-8, 10), (4, 10), (13, 9)]
    for name, cx, cy, col in clusters:
        parts.append(f'  <circle cx="{cx}" cy="{cy}" r="21" fill="#CCFBF1" opacity="0.55"/>')
        for dx, dy in offsets:
            parts.append(f'  <circle cx="{cx+dx}" cy="{cy+dy}" r="3.2" fill="{col}"/>')
        parts.append(f'  <text x="{cx}" y="{cy+32}" text-anchor="middle" font-size="10" font-weight="800" fill="#0F172A">{name}</text>')

    # EUR comparator dot block (6 cols x 7 rows)
    for r in range(7):
        for c in range(6):
            x = 259 + c * 15
            y = 48 + r * 15.5
            parts.append(f'  <circle cx="{x}" cy="{y}" r="3.4" fill="#64748B"/>')
    parts.append('  <text x="297" y="168" text-anchor="middle" font-size="9" font-weight="700" fill="#475569">5 EUR Cohorts</text>')
    return svg_wrap("\n".join(parts))

# -------------------------------------------------------------------------
# 02. MASK AUDIT: 30 Teal Ticks Inside Mask vs 4 Crimson Ticks Outside
# -------------------------------------------------------------------------
def build_icon_02():
    parts = [
        # Accessible green/teal zone
        '  <rect x="14" y="42" width="248" height="82" rx="10" fill="#F0FDFA" stroke="#0D9488" stroke-width="1.6"/>',
        '  <text x="138" y="32" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0B3D3E">GRCh38 STRICT ACCESSIBILITY MASK</text>',
        # Out-of-mask crimson zone
        '  <rect x="272" y="42" width="74" height="82" rx="10" fill="#FFF1F2" stroke="#BE123C" stroke-width="1.6" stroke-dasharray="4 3"/>',
        '  <text x="309" y="32" text-anchor="middle" font-size="10" font-weight="800" fill="#BE123C">OUTSIDE MASK</text>',
        # Continuous chromosome backbone bar
        '  <rect x="20" y="75" width="320" height="16" rx="8" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1.2"/>',
    ]
    # 30 exact teal ticks inside strict mask
    for i in range(30):
        x = 26 + i * (228.0 / 29.0)
        parts.append(f'  <line x1="{x:.1f}" y1="62" x2="{x:.1f}" y2="104" stroke="#0D9488" stroke-width="2.6" stroke-linecap="round"/>')

    # 4 exact crimson ticks outside strict mask
    for i in range(4):
        x = 285 + i * 16
        parts.append(f'  <line x1="{x}" y1="60" x2="{x}" y2="106" stroke="#BE123C" stroke-width="3.6" stroke-linecap="round"/>')

    # Bottom callout badges
    parts += [
        '  <rect x="34" y="136" width="208" height="36" rx="8" fill="#0B3D3E"/>',
        '  <text x="138" y="151" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">30 Accessible Sites → 0|0</text>',
        '  <text x="138" y="165" text-anchor="middle" font-size="9" fill="#99F6E4">Reference-filled (zero alt calls)</text>',
        '  <rect x="256" y="136" width="92" height="36" rx="8" fill="#BE123C"/>',
        '  <text x="302" y="151" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">4 Sites → ./.</text>',
        '  <text x="302" y="165" text-anchor="middle" font-size="9" fill="#FFE4E6">Retained no-call</text>',
    ]
    return svg_wrap("\n".join(parts))

# -------------------------------------------------------------------------
# 03. ANNOTATION: VCF -> PharmCAT v3.4.0 -> Star-Allele + CPIC 2022 Badge
# -------------------------------------------------------------------------
def build_icon_03():
    parts = [
        # Stage 1: VCF Document Card
        '  <rect x="12" y="34" width="84" height="122" rx="10" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.8"/>',
        '  <rect x="12" y="34" width="84" height="28" rx="10" fill="#334155"/>',
        '  <rect x="12" y="50" width="84" height="12" fill="#334155"/>',
        '  <text x="54" y="52" text-anchor="middle" font-size="11.5" font-weight="800" fill="#FFFFFF">VCF INPUT</text>',
        '  <text x="54" y="82" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0F172A">chr10 · chr12</text>',
        '  <text x="54" y="98" text-anchor="middle" font-size="9.5" font-family="monospace" fill="#0D9488">0|1  1|0  0|0</text>',
        '  <rect x="22" y="114" width="64" height="28" rx="6" fill="#E2E8F0"/>',
        '  <text x="54" y="126" text-anchor="middle" font-size="8.5" font-weight="700" fill="#334155">Mode 1 vs</text>',
        '  <text x="54" y="137" text-anchor="middle" font-size="8.5" font-weight="700" fill="#0B3D3E">Mode 2 VCF</text>',

        # Arrow 1
        '  <line x1="100" y1="95" x2="122" y2="95" stroke="#0B3D3E" stroke-width="2.6" marker-end="url(#arr-teal)"/>',

        # Stage 2: PharmCAT Engine Pill
        '  <rect x="128" y="46" width="102" height="98" rx="14" fill="#0B3D3E"/>',
        '  <text x="179" y="80" text-anchor="middle" font-size="13" font-weight="800" fill="#FFFFFF">PharmCAT</text>',
        '  <rect x="148" y="90" width="62" height="20" rx="10" fill="#0D9488"/>',
        '  <text x="179" y="103.5" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">v3.4.0</text>',
        '  <text x="179" y="129" text-anchor="middle" font-size="8.8" fill="#CCFBF1">Matcher + Phenotyper</text>',

        # Arrow 2
        '  <line x1="234" y1="95" x2="256" y2="95" stroke="#0B3D3E" stroke-width="2.6" marker-end="url(#arr-teal)"/>',

        # Stage 3: Output Stack (Star-Allele + CPIC 2022)
        '  <rect x="262" y="28" width="88" height="60" rx="10" fill="#F0FDFA" stroke="#0D9488" stroke-width="1.8"/>',
        '  <text x="306" y="47" text-anchor="middle" font-size="9" font-weight="800" fill="#0F766E">STAR ALLELES</text>',
        '  <text x="306" y="66" text-anchor="middle" font-size="13" font-weight="800" fill="#0F172A">*1/*2 · *1/*15</text>',
        '  <text x="306" y="80" text-anchor="middle" font-size="8.5" fill="#475569">Diplotype Call</text>',

        '  <rect x="262" y="100" width="88" height="62" rx="10" fill="#FFF1F2" stroke="#BE123C" stroke-width="1.8"/>',
        '  <rect x="272" y="108" width="68" height="19" rx="9" fill="#BE123C"/>',
        '  <text x="306" y="121" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">CPIC 2022</text>',
        '  <text x="306" y="142" text-anchor="middle" font-size="9" font-weight="700" fill="#0F172A">Dose-Specific</text>',
        '  <text x="306" y="154" text-anchor="middle" font-size="8.8" fill="#881337">Drug Guidance</text>',
    ]
    return svg_wrap("\n".join(parts))

# -------------------------------------------------------------------------
# 04. DOSE ANALYSIS: Capsule Icon + 40 mg Low Grey Bar -> 80 mg Tall Crimson Bar
# -------------------------------------------------------------------------
def build_icon_04():
    parts = [
        # Left panel: Dual-Therapy Capsule Icon
        '  <rect x="12" y="14" width="122" height="162" rx="12" fill="#F0FDFA" stroke="#99D5CE" stroke-width="1.6"/>',
        '  <g transform="translate(73, 76) rotate(-32)">',
        '    <rect x="-42" y="-17" width="84" height="34" rx="17" fill="#FFFFFF" stroke="#0B3D3E" stroke-width="2.2"/>',
        '    <path d="M 0 -17 L 25 -17 A 17 17 0 0 1 25 17 L 0 17 Z" fill="#115E59"/>',
        '    <path d="M -25 -17 L 0 -17 L 0 17 L -25 17 A 17 17 0 0 1 -25 -17 Z" fill="#CCFBF1"/>',
        '    <line x1="0" y1="-17" x2="0" y2="17" stroke="#0B3D3E" stroke-width="2"/>',
        '    <rect x="-29" y="-10" width="22" height="5" rx="2.5" fill="#FFFFFF" opacity="0.75"/>',
        '  </g>',
        '  <text x="73" y="136" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0B3D3E">Same Genomes</text>',
        '  <text x="73" y="151" text-anchor="middle" font-size="9" font-weight="600" fill="#475569">Clopidogrel +</text>',
        '  <text x="73" y="163" text-anchor="middle" font-size="9" font-weight="600" fill="#475569">Atorvastatin Dose</text>',

        # Right panel: Dose Jump Chart
        '  <rect x="146" y="14" width="202" height="162" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.6"/>',
        '  <line x1="166" y1="142" x2="332" y2="142" stroke="#94A3B8" stroke-width="1.6"/>',
        # 40 mg bar (low grey)
        '  <rect x="180" y="128" width="44" height="14" rx="4" fill="#94A3B8"/>',
        '  <text x="202" y="122" text-anchor="middle" font-size="11" font-weight="800" fill="#475569">0.46%</text>',
        '  <text x="202" y="159" text-anchor="middle" font-size="10.5" font-weight="800" fill="#334155">40 mg</text>',
        # 80 mg bar (tall crimson)
        '  <rect x="272" y="48" width="44" height="94" rx="5" fill="#BE123C"/>',
        '  <text x="294" y="40" text-anchor="middle" font-size="12" font-weight="800" fill="#BE123C">4.87%</text>',
        '  <text x="294" y="159" text-anchor="middle" font-size="10.5" font-weight="800" fill="#BE123C">80 mg</text>',
        # Curved jump arrow + 10.6x callout
        '  <path d="M 206 108 Q 226 64 264 56" fill="none" stroke="#BE123C" stroke-width="2.4" marker-end="url(#arr-crim)"/>',
        '  <rect x="172" y="46" width="70" height="32" rx="7" fill="#FFF1F2" stroke="#FECDD3" stroke-width="1.4"/>',
        '  <text x="207" y="61" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE123C">10.6× Jump</text>',
        '  <text x="207" y="73" text-anchor="middle" font-size="8.2" font-weight="700" fill="#881337">p = 5.38e-5</text>',
    ]
    return svg_wrap("\n".join(parts))

# -------------------------------------------------------------------------
# 05. COMPRESSION: Clean Funnel (71 -> 17 -> 4) + 5-Fold LOCO Loop
# -------------------------------------------------------------------------
def build_icon_05():
    import math
    parts = [
        # Left: 3-tier funnel
        '  <polygon points="16,24 196,24 166,64 46,64" fill="#99D5CE" stroke="#115E59" stroke-width="1.6"/>',
        '  <text x="106" y="48" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0B3D3E">71 Core Sites</text>',

        '  <polygon points="48,72 164,72 142,112 70,112" fill="#0D9488" stroke="#0B3D3E" stroke-width="1.6"/>',
        '  <text x="106" y="96" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">17 SAS Sites</text>',

        '  <rect x="52" y="122" width="108" height="40" rx="10" fill="#0B3D3E"/>',
        '  <text x="106" y="140" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">4 Markers</text>',
        '  <text x="106" y="154" text-anchor="middle" font-size="8.8" fill="#99F6E4">20% Leaner · Parity</text>',

        # Right: 5-Fold Leak-Free LOCO Ring
        '  <rect x="212" y="14" width="138" height="162" rx="12" fill="#F0FDFA" stroke="#99D5CE" stroke-width="1.6"/>',
        '  <text x="281" y="32" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0B3D3E">LEAK-FREE VALIDATION</text>',
        '  <circle cx="281" cy="100" r="40" fill="none" stroke="#0D9488" stroke-width="2.4" stroke-dasharray="18 7"/>',
        # Arrowhead on loop
        '  <path d="M 317 82 A 40 40 0 0 1 321 100" fill="none" stroke="#0D9488" stroke-width="2.6" marker-end="url(#arr-mid)"/>',
        '  <text x="281" y="96" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0F172A">5-Fold</text>',
        '  <text x="281" y="109" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0F172A">LOCO</text>',
        '  <text x="281" y="164" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0D9488">Jaccard = 0.87</text>',
    ]
    # 5 SAS cohort nodes around the ring
    cohorts = ["GIH", "ITU", "PJL", "BEB", "STU"]
    for idx, cname in enumerate(cohorts):
        ang = -math.pi / 2 + idx * (2 * math.pi / 5)
        nx = 281 + 40 * math.cos(ang)
        ny = 100 + 40 * math.sin(ang)
        fill = "#D97706" if idx == 1 else "#0B3D3E"  # highlight 1 held-out fold in amber
        parts.append(f'  <circle cx="{nx:.1f}" cy="{ny:.1f}" r="13" fill="{fill}" stroke="#FFFFFF" stroke-width="1.8"/>')
        parts.append(f'  <text x="{nx:.1f}" y="{ny+3.5:.1f}" text-anchor="middle" font-size="8.2" font-weight="800" fill="#FFFFFF">{cname}</text>')
    return svg_wrap("\n".join(parts))

# -------------------------------------------------------------------------
# 06. PHASE TEST: Two Parallel Rails Flipping from | (Phased) to / (Unphased)
# -------------------------------------------------------------------------
def build_icon_06():
    parts = [
        # Left box: Phased (|)
        '  <rect x="10" y="14" width="144" height="126" rx="10" fill="#F0FDFA" stroke="#0D9488" stroke-width="1.6"/>',
        '  <text x="82" y="32" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0B3D3E">PHASED  ( | )</text>',
        # Parallel homologue rails
        '  <text x="22" y="69" font-size="9" font-weight="800" fill="#475569">H1</text>',
        '  <line x1="40" y1="65" x2="142" y2="65" stroke="#64748B" stroke-width="4.5" stroke-linecap="round"/>',
        '  <text x="22" y="109" font-size="9" font-weight="800" fill="#475569">H2</text>',
        '  <line x1="40" y1="105" x2="142" y2="105" stroke="#64748B" stroke-width="4.5" stroke-linecap="round"/>',
        # Colored allele dots (trans)
        '  <circle cx="68" cy="65" r="10" fill="#0D9488" stroke="#FFFFFF" stroke-width="1.8"/>',
        '  <text x="68" y="68.5" text-anchor="middle" font-size="8.5" font-weight="800" fill="#FFFFFF">*37</text>',
        '  <circle cx="114" cy="105" r="10" fill="#BE123C" stroke="#FFFFFF" stroke-width="1.8"/>',
        '  <text x="114" y="108.5" text-anchor="middle" font-size="8.5" font-weight="800" fill="#FFFFFF">*5</text>',
        '  <text x="82" y="130" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0F766E">Known: *5 / *37 (trans)</text>',

        # Center transition badge | -> /
        '  <rect x="160" y="62" width="40" height="28" rx="14" fill="#D97706"/>',
        '  <text x="180" y="80" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">| → /</text>',

        # Right box: Unphased (/)
        '  <rect x="206" y="14" width="144" height="126" rx="10" fill="#FFFBEB" stroke="#D97706" stroke-width="1.6" stroke-dasharray="4 3"/>',
        '  <text x="278" y="32" text-anchor="middle" font-size="10.5" font-weight="800" fill="#B45309">UNPHASED  ( / )</text>',
        '  <line x1="226" y1="65" x2="332" y2="65" stroke="#CBD5E1" stroke-width="4.5" stroke-linecap="round"/>',
        '  <line x1="226" y1="105" x2="332" y2="105" stroke="#CBD5E1" stroke-width="4.5" stroke-linecap="round"/>',
        # Phase-stripped shield overlay
        '  <rect x="234" y="49" width="90" height="72" rx="8" fill="#FEF3C7" stroke="#D97706" stroke-width="1.4" stroke-dasharray="3 2"/>',
        '  <circle cx="258" cy="70" r="8" fill="#0D9488" opacity="0.65"/>',
        '  <circle cx="300" cy="70" r="8" fill="#BE123C" opacity="0.65"/>',
        '  <text x="279" y="96" text-anchor="middle" font-size="9.5" font-weight="800" fill="#92400E">cis or trans?</text>',
        '  <text x="279" y="110" text-anchor="middle" font-size="8.5" font-weight="700" fill="#B45309">*1/*15 ↔ *5/*37</text>',
        '  <text x="278" y="130" text-anchor="middle" font-size="9.2" font-weight="700" fill="#92400E">Diplotype swaps</text>',

        # Bottom summary ribbon
        '  <rect x="26" y="150" width="308" height="28" rx="14" fill="#0B3D3E"/>',
        '  <text x="180" y="168" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">CPIC Activity Score = 0.5  →  0.00% SAS Phenotype Shift</text>',
    ]
    return svg_wrap("\n".join(parts))

def main():
    icons = [
        ("icon_01_cohort.svg",      "01. Cohort Filtering",        build_icon_01()),
        ("icon_02_mask_audit.svg",  "02. Data Completeness Audit", build_icon_02()),
        ("icon_03_annotation.svg",  "03. Pharmacogenomic Annotation", build_icon_03()),
        ("icon_04_dose_analysis.svg","04. Dose-Stratified Analysis", build_icon_04()),
        ("icon_05_compression.svg", "05. Panel Compression & LOCO", build_icon_05()),
        ("icon_06_phase_test.svg",  "06. Phase-Sensitivity Test",  build_icon_06()),
    ]

    cards_html = []
    for fname, title, svg_code in icons:
        path = os.path.join(OUT_DIR, fname)
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg_code)
        print(f"[OK] {path}")
        png_name = fname.replace(".svg", ".png")
        cards_html.append(f"""
        <div class="card">
          <div class="head"><strong>{html.escape(title)}</strong><code>{fname}</code></div>
          <div class="svg-box" data-png="{png_name}">{svg_code}</div>
          <button class="dl-btn" onclick="downloadPng(this, '{png_name}')">Download 4× HD PNG (1440×760)</button>
        </div>""")

    preview_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Materials &amp; Methods — 6 Vector Icons Preview</title>
  <style>
    body {{ font-family: {FONT}; background: #EEF7F6; color: #0F172A; margin: 0; padding: 24px; }}
    h1 {{ margin: 0 0 6px; color: #0B3D3E; font-size: 20px; }}
    p {{ margin: 0 0 18px; color: #475569; font-size: 13.5px; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(380px, 1fr)); gap: 16px; max-width: 1240px; }}
    .card {{ background: #FFFFFF; border: 1.5px solid #B8DBD7; border-radius: 12px; padding: 14px; }}
    .head {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; font-size: 13px; }}
    code {{ font-size: 11px; color: #0F766E; background: #F0FDFA; padding: 2px 6px; border-radius: 5px; }}
    .svg-box {{ display: flex; justify-content: center; background: #FFFFFF; border: 1px dashed #CBD5E1; border-radius: 8px; padding: 6px; }}
    .svg-box svg {{ width: 100%; height: auto; }}
    .dl-btn {{ margin-top: 10px; width: 100%; padding: 8px; border: none; border-radius: 7px; background: #0B3D3E; color: #FFFFFF; font-weight: 700; cursor: pointer; font-size: 12px; }}
    .dl-btn:hover {{ background: #115E59; }}
  </style>
</head>
<body>
  <h1>Materials &amp; Methods — 6 Original Poster Icons (Vector SVG)</h1>
  <p>Drag the <code>.svg</code> files directly into Canva, Figma, or PowerPoint for razor-sharp print quality — or click below to export transparent 4× HD PNGs.</p>
  <div class="grid">{''.join(cards_html)}</div>
  <script>
    function downloadPng(btn, filename) {{
      const svgEl = btn.parentElement.querySelector('svg');
      const xml = new XMLSerializer().serializeToString(svgEl);
      const b64 = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(xml)));
      const img = new Image();
      img.onload = () => {{
        const c = document.createElement('canvas');
        c.width = 1440; c.height = 760;
        const ctx = c.getContext('2d');
        ctx.drawImage(img, 0, 0, c.width, c.height);
        const a = document.createElement('a');
        a.download = filename;
        a.href = c.toDataURL('image/png');
        a.click();
      }};
      img.src = b64;
    }}
  </script>
</body>
</html>"""

    prev_path = os.path.join(OUT_DIR, "preview_and_export.html")
    with open(prev_path, "w", encoding="utf-8") as f:
        f.write(preview_html)
    print(f"[SUCCESS] Preview & PNG exporter ready -> {prev_path}")

if __name__ == "__main__":
    main()
