#!/usr/bin/env python3
"""
scripts/ext09g_center_card1_slope_fingerprint.py
Center Column Card 1 (Top Box — matches Card 2's exact 1000x760 geometry):
- Panel A: Dose Escalation Slope Chart (0.46% -> 4.87%, 10.5x jump, p = 5.38e-5)
- Panel B: 5-Cohort Reference Fingerprint (ITU 7.87%, BEB 6.58%, STU 5.49%, PJL 4.49%, GIH 0.00%)
  with uniform 0% -> 8% color-intensity scale legend and reference-cohort caveat.
Exports locked 2000x1520 transparent HD PNG via Chrome.
"""

import os

OUT_DIR = "results/extension/poster_assets/center_results_v2"
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Roboto, Arial, sans-serif"

# Linear 0% -> 8% intensity ramp matching the legend gradient:
# 0% (#F8FAFC) -> 5% (#E11D48) -> 8% (#881337)
COHORTS = [
    ("ITU", "Telugu",   "7.87%", "7/89", "#881337", "#FFFFFF", "#FFE4E6", "#881337"),
    ("BEB", "Bengali",  "6.58%", "5/76", "#AD163E", "#FFFFFF", "#FFE4E6", "#AD163E"),
    ("STU", "Tamil",    "5.49%", "5/91", "#CE1A45", "#FFFFFF", "#FFE4E6", "#CE1A45"),
    ("PJL", "Punjabi",  "4.49%", "4/89", "#E5345B", "#FFFFFF", "#FFE4E6", "#E5345B"),
    ("GIH", "Gujarati", "0.00%", "0/86", "#F8FAFC", "#475569", "#64748B", "#CBD5E1"),
]

tiles_svg = []
tile_w = 166
tile_gap = 20
start_x = 44
for idx, (code, name, pct, frac, bg, fg, sub_fg, border) in enumerate(COHORTS):
    x = start_x + idx * (tile_w + tile_gap)
    is_zero = (code == "GIH")
    stroke_dash = ' stroke-dasharray="6 4"' if is_zero else ""
    tiles_svg.append(f'''
  <!-- Tile {code} -->
  <rect x="{x}" y="510" width="{tile_w}" height="142" rx="16" fill="#0B3D3E" opacity="0.06" transform="translate(0, 4)"/>
  <rect x="{x}" y="510" width="{tile_w}" height="142" rx="16" fill="{bg}" stroke="{border}" stroke-width="2"{stroke_dash}/>
  {"" if is_zero else f'<rect x="{x+10}" y="516" width="{tile_w-20}" height="10" rx="5" fill="#FFFFFF" opacity="0.18"/>'}
  <text x="{x + tile_w/2:.0f}" y="546" text-anchor="middle" font-family="{FONT}" font-size="22" font-weight="800" fill="{fg}" letter-spacing="0.5">{code}</text>
  <text x="{x + tile_w/2:.0f}" y="569" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="700" fill="{sub_fg}">{name}</text>
  <text x="{x + tile_w/2:.0f}" y="616" text-anchor="middle" font-family="{FONT}" font-size="36" font-weight="800" fill="{fg}">{pct}</text>
  <text x="{x + tile_w/2:.0f}" y="639" text-anchor="middle" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{sub_fg}">({frac})</text>
''')

SVG_CARD1 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 760" width="1000" height="760">
  <defs>
    <linearGradient id="c1_hdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#072D2E"/>
      <stop offset="100%" stop-color="#115E59"/>
    </linearGradient>
    <linearGradient id="c1_slope_area" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#E11D48" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#E11D48" stop-opacity="0.02"/>
    </linearGradient>
    <linearGradient id="c1_slope_line" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0%" stop-color="#64748B"/>
      <stop offset="35%" stop-color="#E11D48"/>
      <stop offset="100%" stop-color="#9F1239"/>
    </linearGradient>
    <linearGradient id="c1_legend" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="62.5%" stop-color="#E11D48"/>
      <stop offset="100%" stop-color="#881337"/>
    </linearGradient>
    <linearGradient id="c1_badge" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFF5F6"/>
      <stop offset="100%" stop-color="#FFE4E6"/>
    </linearGradient>
  </defs>

  <!-- Layered elevation shadow -->
  <rect x="14" y="24" width="972" height="722" rx="22" fill="#0B3D3E" opacity="0.04"/>
  <rect x="14" y="19" width="972" height="722" rx="22" fill="#0B3D3E" opacity="0.05"/>
  <rect x="14" y="15" width="972" height="722" rx="22" fill="#0B3D3E" opacity="0.07"/>

  <!-- Card frame -->
  <rect x="14" y="10" width="972" height="726" rx="22" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="2"/>

  <!-- Flush Gradient Header -->
  <path d="M 36 10 H 964 A 22 22 0 0 1 986 32 V 86 H 14 V 32 A 22 22 0 0 1 36 10 Z" fill="url(#c1_hdr)"/>
  <line x1="14" y1="86" x2="986" y2="86" stroke="#5EEAD4" stroke-width="2" opacity="0.5"/>

  <!-- Header Icon: Rising Slope Trend -->
  <circle cx="58" cy="48" r="20" fill="#FFFFFF" opacity="0.14"/>
  <line x1="46" y1="56" x2="69" y2="39" stroke="#FDA4AF" stroke-width="3.2" stroke-linecap="round"/>
  <circle cx="46" cy="56" r="4" fill="#99F6E4"/>
  <circle cx="69" cy="39" r="4.5" fill="#FDA4AF"/>

  <text x="92" y="57" font-family="{FONT}" font-size="24.5" font-weight="800" fill="#FFFFFF" letter-spacing="0.4">FIG 1. DOSE ESCALATION JUMP &amp; COHORT FINGERPRINT</text>

  <!-- ================================================================= -->
  <!-- PANEL A: DOSE ESCALATION SLOPE CHART (40 mg -> 80 mg)             -->
  <!-- ================================================================= -->
  <text x="44" y="128" font-family="{FONT}" font-size="22.5" font-weight="800" fill="#0B3D3E">A. Dual Clopidogrel + Atorvastatin Alerts (SAS, N = 431)</text>
  <line x1="44" y1="142" x2="956" y2="142" stroke="#E2E8F0" stroke-width="1.6"/>

  <!-- Slope Chart Plot Area (y: 0% = 342, 6% = 174 -> 28 px per 1%) -->
  <!-- 0.46% -> y = 342 - 12.9 = 329 | 4.87% -> y = 342 - 136.4 = 206 -->
  <!-- Horizontal subtle gridlines -->
  <line x1="250" y1="342" x2="750" y2="342" stroke="#CBD5E1" stroke-width="1.8"/>
  <line x1="250" y1="272" x2="750" y2="272" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="5 4"/>
  <line x1="250" y1="202" x2="750" y2="202" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="5 4"/>

  <!-- Left & Right Vertical Dose Rails -->
  <line x1="280" y1="176" x2="280" y2="348" stroke="#94A3B8" stroke-width="2.2" stroke-dasharray="4 4"/>
  <line x1="720" y1="176" x2="720" y2="348" stroke="#FDA4AF" stroke-width="2.4" stroke-dasharray="4 4"/>

  <!-- Subtle Shaded Wedge Under Rising Slope -->
  <polygon points="280,342 280,329 720,206 720,342" fill="url(#c1_slope_area)"/>

  <!-- Thick Rising Slope Connector -->
  <line x1="280" y1="329" x2="720" y2="206" stroke="url(#c1_slope_line)" stroke-width="8" stroke-linecap="round"/>

  <!-- Left Endpoint (40 mg: 0.46%) -->
  <circle cx="280" cy="329" r="14" fill="#64748B" stroke="#FFFFFF" stroke-width="4"/>
  <text x="256" y="324" text-anchor="end" font-family="{FONT}" font-size="42" font-weight="800" fill="#475569">0.46%</text>
  <text x="256" y="352" text-anchor="end" font-family="{FONT}" font-size="20" font-weight="700" fill="#64748B">2 / 431</text>

  <!-- Right Endpoint (80 mg: 4.87%) -->
  <circle cx="720" cy="206" r="22" fill="#BE123C" opacity="0.18"/>
  <circle cx="720" cy="206" r="15" fill="#BE123C" stroke="#FFFFFF" stroke-width="4"/>
  <text x="748" y="213" text-anchor="start" font-family="{FONT}" font-size="46" font-weight="800" fill="#BE123C">4.87%</text>
  <text x="748" y="242" text-anchor="start" font-family="{FONT}" font-size="20" font-weight="700" fill="#9F1239">21 / 431</text>

  <!-- Prominent 10.5x Increase Callout Beside Rising Line -->
  <rect x="352" y="162" width="276" height="84" rx="16" fill="#BE123C" opacity="0.06" transform="translate(0, 4)"/>
  <rect x="352" y="162" width="276" height="84" rx="16" fill="url(#c1_badge)" stroke="#FDA4AF" stroke-width="2"/>
  <text x="490" y="205" text-anchor="middle" font-family="{FONT}" font-size="36" font-weight="800" fill="#BE123C">10.5× increase</text>
  <text x="490" y="232" text-anchor="middle" font-family="{FONT}" font-size="18.5" font-weight="700" fill="#881337"><tspan font-style="italic">p</tspan> = 5.38 × 10⁻⁵ (same genomes)</text>

  <!-- Bottom X-Axis Dose Pills -->
  <rect x="192" y="356" width="176" height="40" rx="11" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.6"/>
  <text x="280" y="383" text-anchor="middle" font-family="{FONT}" font-size="20.5" font-weight="800" fill="#334155">Atorvastatin 40 mg</text>

  <rect x="632" y="356" width="176" height="40" rx="11" fill="#FFF1F2" stroke="#FDA4AF" stroke-width="1.8"/>
  <text x="720" y="383" text-anchor="middle" font-family="{FONT}" font-size="20.5" font-weight="800" fill="#BE123C">Atorvastatin 80 mg</text>

  <!-- Section Divider -->
  <line x1="44" y1="420" x2="956" y2="420" stroke="#CBD5E1" stroke-width="1.8" stroke-dasharray="6 4"/>

  <!-- ================================================================= -->
  <!-- PANEL B: 5-COHORT REFERENCE FINGERPRINT (80 mg)                   -->
  <!-- ================================================================= -->
  <text x="44" y="458" font-family="{FONT}" font-size="22.5" font-weight="800" fill="#0B3D3E">B. South Asian Cohort Fingerprint at 80 mg Atorvastatin</text>

  <!-- Identical Continuous Scale Legend (Right-Aligned on Header Row) -->
  <text x="698" y="456" text-anchor="end" font-family="{FONT}" font-size="15.5" font-weight="700" fill="#475569">0%</text>
  <rect x="706" y="442" width="198" height="16" rx="8" fill="url(#c1_legend)" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="912" y="456" text-anchor="start" font-family="{FONT}" font-size="15.5" font-weight="800" fill="#881337">8%</text>

  <line x1="44" y1="474" x2="956" y2="474" stroke="#E2E8F0" stroke-width="1.6"/>

  <!-- 5 Uniformly Scaled Cohort Tiles -->
  {"".join(tiles_svg)}

  <!-- Scientific Reference-Cohort Caveat & P-Value Bar -->
  <rect x="44" y="670" width="912" height="50" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="66" y="701" font-family="{FONT}" font-size="17.5" font-weight="700" fill="#334155">
    1000G reference-genome cohorts (not clinical prevalence) · <tspan font-weight="800" fill="#BE123C">ITU vs. GIH: </tspan><tspan font-style="italic" font-weight="800" fill="#BE123C">p</tspan><tspan font-weight="800" fill="#BE123C"> = 0.0139</tspan>
  </text>
</svg>
'''

svg_path = os.path.join(OUT_DIR, "poster_center_card1_slope_fingerprint.svg")
with open(svg_path, "w", encoding="utf-8") as f:
    f.write(SVG_CARD1)

PREVIEW_HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Center Card 1 — Slope Chart &amp; Cohort Fingerprint</title>
  <style>
    body {{ font-family: {FONT}; background: #E6F4F1; color: #0F172A; margin: 0; padding: 24px; display: flex; flex-direction: column; align-items: center; }}
    .bar {{ width: 100%; max-width: 1000px; display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; flex-wrap: wrap; gap: 12px; }}
    h1 {{ margin: 0 0 4px; font-size: 19px; color: #0B3D3E; }}
    p {{ margin: 0; font-size: 13px; color: #475569; }}
    button {{ border: none; border-radius: 8px; padding: 10px 18px; font-weight: 700; font-size: 13px; cursor: pointer; background: #0B3D3E; color: #fff; }}
    button:hover {{ background: #115E59; }}
    .stage {{ width: 100%; max-width: 1000px; background: #fff; border: 1.5px dashed #99D5CE; border-radius: 14px; padding: 12px; box-sizing: border-box; }}
    .stage svg {{ width: 100%; height: auto; display: block; }}
  </style>
</head>
<body>
  <div class="bar">
    <div>
      <h1>Center Card 1 — Dose Escalation Slope Chart &amp; Cohort Fingerprint</h1>
      <p>Export as <strong>2000×1520 Transparent HD PNG</strong> to stack directly above Card 2 in Canva.</p>
    </div>
    <button onclick="exportPng()">Download Transparent HD PNG (2000×1520)</button>
  </div>
  <div class="stage" id="wrap">{SVG_CARD1}</div>
  <script>
    function exportPng() {{
      const xml = new XMLSerializer().serializeToString(document.querySelector('#wrap svg'));
      const img = new Image();
      img.onload = () => {{
        const c = document.createElement('canvas');
        c.width = 2000; c.height = 1520;
        c.getContext('2d').drawImage(img, 0, 0, 2000, 1520);
        const a = document.createElement('a');
        a.download = 'poster_center_card1_slope_fingerprint.png';
        a.href = c.toDataURL('image/png');
        a.click();
      }};
      img.src = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(xml)));
    }}
  </script>
</body>
</html>
'''

html_path = os.path.join(OUT_DIR, "preview_card1.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(PREVIEW_HTML)
print(f"[SUCCESS] Card 1 ready -> {html_path}")
