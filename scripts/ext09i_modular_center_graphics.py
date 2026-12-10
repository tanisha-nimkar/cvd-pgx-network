#!/usr/bin/env python3
"""
scripts/ext09i_modular_center_graphics.py
Generates 5 standalone, publication-grade modular visual assets:
  1. center_01_dose_slope.svg       (1000x340) -> 2000x680 HD PNG
  2. center_02_cohort_fingerprint.svg (1000x260) -> 2000x520 HD PNG
  3. center_03_panel_compression.svg  (1000x280) -> 2000x560 HD PNG
  4. center_04_mask_sieve.svg         (740x320)  -> 1480x640 HD PNG  [3/4 Box]
  5. center_05_qr_card.svg            (240x320)  -> 480x640 HD PNG   [1/4 Box]
"""

import os
import io
import base64
import qrcode
from qrcode.image.svg import SvgPathImage

OUT_DIR = "results/extension/poster_assets/center_modular"
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Roboto, Arial, sans-serif"

# -------------------------------------------------------------------------
# 1. DOSE SURGE SLOPE CHART (1000 x 340)
# -------------------------------------------------------------------------
SVG_G1 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 340" width="1000" height="340">
  <defs>
    <linearGradient id="g1_hdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#072D2E"/><stop offset="100%" stop-color="#115E59"/>
    </linearGradient>
    <linearGradient id="g1_curve" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0%" stop-color="#64748B"/>
      <stop offset="35%" stop-color="#E11D48"/>
      <stop offset="100%" stop-color="#881337"/>
    </linearGradient>
    <linearGradient id="g1_area" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#E11D48" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#E11D48" stop-opacity="0.01"/>
    </linearGradient>
    <linearGradient id="g1_badge" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFF5F6"/><stop offset="100%" stop-color="#FFE4E6"/>
    </linearGradient>
  </defs>

  <!-- Shadow & Container -->
  <rect x="10" y="16" width="980" height="316" rx="20" fill="#0B3D3E" opacity="0.05"/>
  <rect x="10" y="10" width="980" height="320" rx="20" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="2"/>

  <!-- Header -->
  <path d="M 30 10 H 970 A 20 20 0 0 1 990 30 V 58 H 10 V 30 A 20 20 0 0 1 30 10 Z" fill="url(#g1_hdr)"/>
  <line x1="10" y1="58" x2="990" y2="58" stroke="#5EEAD4" stroke-width="1.8" opacity="0.5"/>
  <text x="32" y="40" font-family="{FONT}" font-size="22" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">1. DOSE ESCALATION RISK JUMP</text>
  <text x="968" y="39" text-anchor="end" font-family="{FONT}" font-size="16" font-weight="700" fill="#99F6E4">Atorvastatin + Clopidogrel (SAS, N = 431)</text>

  <!-- Baseline & Shaded Area -->
  <line x1="140" y1="262" x2="860" y2="262" stroke="#CBD5E1" stroke-width="1.8"/>
  <path d="M 180 262 L 180 248 C 420 248, 520 128, 800 128 L 800 262 Z" fill="url(#g1_area)"/>
  <path d="M 180 248 C 420 248, 520 128, 800 128" fill="none" stroke="url(#g1_curve)" stroke-width="9" stroke-linecap="round"/>

  <!-- Left Anchor: 40 mg (0.46%) -->
  <circle cx="180" cy="248" r="14" fill="#64748B" stroke="#FFFFFF" stroke-width="4"/>
  <text x="148" y="246" text-anchor="end" font-family="{FONT}" font-size="44" font-weight="800" fill="#475569">0.46%</text>
  <rect x="54" y="258" width="114" height="30" rx="15" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.4"/>
  <text x="111" y="279" text-anchor="middle" font-family="{FONT}" font-size="17.5" font-weight="800" fill="#334155">40 mg</text>

  <!-- Right Anchor: 80 mg (4.87%) -->
  <circle cx="800" cy="128" r="24" fill="#BE123C" opacity="0.18"/>
  <circle cx="800" cy="128" r="15" fill="#BE123C" stroke="#FFFFFF" stroke-width="4"/>
  <text x="834" y="136" text-anchor="start" font-family="{FONT}" font-size="48" font-weight="800" fill="#BE123C">4.87%</text>
  <rect x="834" y="152" width="118" height="32" rx="16" fill="#FFF1F2" stroke="#FDA4AF" stroke-width="1.6"/>
  <text x="893" y="174" text-anchor="middle" font-family="{FONT}" font-size="18" font-weight="800" fill="#BE123C">80 mg</text>

  <!-- Giant 10.5x Surge Badge -->
  <rect x="340" y="88" width="280" height="92" rx="18" fill="#BE123C" opacity="0.06" transform="translate(0, 4)"/>
  <rect x="340" y="88" width="280" height="92" rx="18" fill="url(#g1_badge)" stroke="#FDA4AF" stroke-width="2"/>
  <text x="480" y="142" text-anchor="middle" font-family="{FONT}" font-size="52" font-weight="800" fill="#BE123C">10.5× JUMP</text>
  <text x="480" y="168" text-anchor="middle" font-family="{FONT}" font-size="17" font-weight="700" fill="#881337"><tspan font-style="italic">p</tspan> = 5.38 × 10⁻⁵ (Same Genomes)</text>
</svg>
'''

# -------------------------------------------------------------------------
# 2. 5-COHORT REFERENCE FINGERPRINT (1000 x 260)
# -------------------------------------------------------------------------
COHORTS = [
    ("ITU", "Telugu",   "7.87%", "#881337", "#FFFFFF", "#881337", False),
    ("BEB", "Bengali",  "6.58%", "#AD163E", "#FFFFFF", "#AD163E", False),
    ("STU", "Tamil",    "5.49%", "#CE1A45", "#FFFFFF", "#CE1A45", False),
    ("PJL", "Punjabi",  "4.49%", "#E5345B", "#FFFFFF", "#E5345B", False),
    ("GIH", "Gujarati", "0.00%", "#FFFFFF", "#475569", "#94A3B8", True),
]

medallions_svg = []
xs = [132, 316, 500, 684, 868]
for cx, (code, name, pct, bg, fg, ec, is_zero) in zip(xs, COHORTS):
    dash = ' stroke-dasharray="7 5"' if is_zero else ""
    gloss = "" if is_zero else f'<ellipse cx="{cx}" cy="132" rx="28" ry="10" fill="#FFFFFF" opacity="0.18"/>'
    shadow = "" if is_zero else f'<circle cx="{cx}" cy="162" r="50" fill="#881337" opacity="0.13"/>'
    medallions_svg.append(f'''
  {shadow}
  <circle cx="{cx}" cy="158" r="50" fill="{bg}" stroke="{ec}" stroke-width="2.6"{dash}/>
  {gloss}
  <text x="{cx}" y="146" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="800" fill="{fg}" letter-spacing="0.5">{code}</text>
  <text x="{cx}" y="180" text-anchor="middle" font-family="{FONT}" font-size="26" font-weight="800" fill="{fg}">{pct}</text>
  <text x="{cx}" y="228" text-anchor="middle" font-family="{FONT}" font-size="17.5" font-weight="700" fill="#334155">{name}</text>
''')

SVG_G2 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 260" width="1000" height="260">
  <defs>
    <linearGradient id="g2_hdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#072D2E"/><stop offset="100%" stop-color="#115E59"/>
    </linearGradient>
    <linearGradient id="g2_legend" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="60%" stop-color="#E11D48"/>
      <stop offset="100%" stop-color="#881337"/>
    </linearGradient>
  </defs>

  <rect x="10" y="16" width="980" height="236" rx="20" fill="#0B3D3E" opacity="0.05"/>
  <rect x="10" y="10" width="980" height="240" rx="20" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="2"/>

  <!-- Header -->
  <path d="M 30 10 H 970 A 20 20 0 0 1 990 30 V 58 H 10 V 30 A 20 20 0 0 1 30 10 Z" fill="url(#g2_hdr)"/>
  <line x1="10" y1="58" x2="990" y2="58" stroke="#5EEAD4" stroke-width="1.8" opacity="0.5"/>
  <text x="32" y="40" font-family="{FONT}" font-size="22" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">2. SOUTH ASIAN COHORT FINGERPRINT (80 mg Atorvastatin)</text>

  <!-- Continuous Intensity Legend -->
  <text x="734" y="39" text-anchor="end" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#CCFBF1">0%</text>
  <rect x="742" y="27" width="168" height="15" rx="7.5" fill="url(#g2_legend)" stroke="#5EEAD4" stroke-width="1"/>
  <text x="918" y="39" text-anchor="start" font-family="{FONT}" font-size="14.5" font-weight="800" fill="#FFFFFF">8%</text>

  <!-- 5 Medallions -->
  {"".join(medallions_svg)}
</svg>
'''

# -------------------------------------------------------------------------
# 3. ASSAY CHIP COMPRESSION (1000 x 280)
# -------------------------------------------------------------------------
probes_left = []
for px in [92, 154, 216, 278, 340]:
    probes_left.append(f'''
  <circle cx="{px}" cy="142" r="18" fill="#64748B" stroke="#CBD5E1" stroke-width="2.2"/>
  <circle cx="{px}" cy="142" r="8" fill="#E2E8F0"/>
''')

probes_right = []
for idx, px in enumerate([660, 722, 784, 846, 908]):
    if idx < 4:
        probes_right.append(f'''
  <circle cx="{px}" cy="142" r="21" fill="#14B8A6" opacity="0.18"/>
  <circle cx="{px}" cy="142" r="18" fill="#0D9488" stroke="#0B3D3E" stroke-width="2"/>
  <circle cx="{px}" cy="142" r="7" fill="#CCFBF1"/>
''')
    else:
        probes_right.append(f'''
  <circle cx="{px}" cy="142" r="18" fill="#FFFFFF" stroke="#94A3B8" stroke-width="2.4" stroke-dasharray="5 4"/>
  <text x="{px}" y="148" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="800" fill="#94A3B8">−</text>
''')

SVG_G3 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 280" width="1000" height="280">
  <defs>
    <linearGradient id="g3_hdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0D4F4F"/><stop offset="100%" stop-color="#0D9488"/>
    </linearGradient>
    <marker id="g3_arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0D9488"/>
    </marker>
  </defs>

  <rect x="10" y="16" width="980" height="256" rx="20" fill="#0B3D3E" opacity="0.05"/>
  <rect x="10" y="10" width="980" height="260" rx="20" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="2"/>

  <!-- Header -->
  <path d="M 30 10 H 970 A 20 20 0 0 1 990 30 V 58 H 10 V 30 A 20 20 0 0 1 30 10 Z" fill="url(#g3_hdr)"/>
  <line x1="10" y1="58" x2="990" y2="58" stroke="#99F6E4" stroke-width="1.8" opacity="0.5"/>
  <text x="32" y="40" font-family="{FONT}" font-size="22" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">3. TARGETED ASSAY PANEL COMPRESSION</text>
  <text x="968" y="39" text-anchor="end" font-family="{FONT}" font-size="16" font-weight="700" fill="#CCFBF1">Actionability Concordance Parity (SAS)</text>

  <!-- Left Chip: 5-Marker -->
  <rect x="42" y="76" width="348" height="174" rx="18" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2"/>
  <text x="216" y="106" text-anchor="middle" font-family="{FONT}" font-size="18.5" font-weight="800" fill="#475569" letter-spacing="0.5">5-MARKER COMPARATOR</text>
  {"".join(probes_left)}
  <text x="216" y="224" text-anchor="middle" font-family="{FONT}" font-size="46" font-weight="800" fill="#475569">80.98%</text>

  <!-- Center Bridge: -0.07 pp + LOCO -->
  <line x1="400" y1="142" x2="598" y2="142" stroke="#0D9488" stroke-width="4" marker-end="url(#g3_arr)"/>
  <rect x="416" y="98" width="168" height="78" rx="16" fill="#0B3D3E"/>
  <text x="500" y="140" text-anchor="middle" font-family="{FONT}" font-size="31" font-weight="800" fill="#FFFFFF">−0.07 pp</text>
  <text x="500" y="164" text-anchor="middle" font-family="{FONT}" font-size="15.5" font-weight="700" fill="#99F6E4">−1 Marker Parity</text>

  <rect x="410" y="196" width="180" height="36" rx="18" fill="#F0FDFA" stroke="#0D9488" stroke-width="1.6"/>
  <text x="500" y="220" text-anchor="middle" font-family="{FONT}" font-size="17" font-weight="800" fill="#0B3D3E">LOCO · J = 0.87</text>

  <!-- Right Chip: 4-Marker (Ours) -->
  <rect x="610" y="76" width="348" height="174" rx="18" fill="#F0FDFA" stroke="#0D9488" stroke-width="2.2"/>
  <text x="784" y="106" text-anchor="middle" font-family="{FONT}" font-size="18.5" font-weight="800" fill="#0B3D3E" letter-spacing="0.5">4-MARKER PANEL (OURS)</text>
  {"".join(probes_right)}
  <text x="784" y="224" text-anchor="middle" font-family="{FONT}" font-size="46" font-weight="800" fill="#0B3D3E">80.91%</text>
</svg>
'''

# -------------------------------------------------------------------------
# 4. MASK AUDIT SANKEY SIEVE (740 x 320 — Sized for 3/4ths of Bottom Box)
# -------------------------------------------------------------------------
SVG_G4 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 320" width="740" height="320">
  <defs>
    <linearGradient id="g4_hdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#072D2E"/><stop offset="100%" stop-color="#115E59"/>
    </linearGradient>
    <linearGradient id="g4_flow_teal" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0D9488" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#5EEAD4" stop-opacity="0.45"/>
    </linearGradient>
    <linearGradient id="g4_flow_crim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#BE123C" stop-opacity="0.88"/>
      <stop offset="100%" stop-color="#FDA4AF" stop-opacity="0.55"/>
    </linearGradient>
  </defs>

  <rect x="8" y="14" width="724" height="298" rx="18" fill="#0B3D3E" opacity="0.05"/>
  <rect x="8" y="8" width="724" height="304" rx="18" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="2"/>

  <!-- Header -->
  <path d="M 26 8 H 714 A 18 18 0 0 1 732 26 V 56 H 8 V 26 A 18 18 0 0 1 26 8 Z" fill="url(#g4_hdr)"/>
  <line x1="8" y1="56" x2="732" y2="56" stroke="#5EEAD4" stroke-width="1.6" opacity="0.5"/>
  <text x="28" y="38" font-family="{FONT}" font-size="20" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">4. ACCESSIBILITY-MASK AUDIT</text>
  <text x="712" y="37" text-anchor="end" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#99F6E4">PharmCAT Core QC Gate</text>

  <!-- Left Input: 34 Missing Sites -->
  <rect x="26" y="94" width="138" height="152" rx="16" fill="#F1F5F9" stroke="#64748B" stroke-width="2"/>
  <text x="95" y="162" text-anchor="middle" font-family="{FONT}" font-size="52" font-weight="800" fill="#0F172A">34</text>
  <text x="95" y="196" text-anchor="middle" font-family="{FONT}" font-size="16.5" font-weight="800" fill="#475569">Missing Core</text>
  <text x="95" y="218" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="#64748B">Coordinates</text>

  <!-- Connecting Trunk to Filter Gate -->
  <rect x="164" y="132" width="76" height="76" fill="#CBD5E1" opacity="0.55"/>

  <!-- Proportional Curved Flow Ribbons -->
  <path d="M 276 132 C 344 132, 344 76, 404 76 L 404 176 C 344 176, 344 208, 276 208 Z" fill="url(#g4_flow_teal)"/>
  <path d="M 276 208 C 344 208, 344 228, 404 228 L 404 246 C 344 246, 344 226, 276 226 Z" fill="url(#g4_flow_crim)"/>

  <!-- Vertical Optical Sieve Gate -->
  <rect x="238" y="74" width="40" height="194" rx="20" fill="#0B3D3E" stroke="#5EEAD4" stroke-width="2.2"/>
  <text x="258" y="171" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="800" fill="#FFFFFF" letter-spacing="1.4" transform="rotate(-90 258 171)">STRICT MASK</text>

  <!-- Top Output: 30 Accessible (0|0) -->
  <rect x="404" y="74" width="308" height="114" rx="16" fill="#F0FDFA" stroke="#0D9488" stroke-width="2.2"/>
  <rect x="416" y="86" width="78" height="90" rx="12" fill="#0F766E"/>
  <text x="455" y="148" text-anchor="middle" font-family="{FONT}" font-size="46" font-weight="800" fill="#FFFFFF">30</text>
  <text x="510" y="112" font-family="{FONT}" font-size="20" font-weight="800" fill="#0B3D3E">Accessible → 0|0</text>
  <text x="510" y="142" font-family="{FONT}" font-size="19" font-weight="800" fill="#0F766E"><tspan font-style="italic">SLCO1B1</tspan>: 32.9% → 98.2%</text>
  <text x="510" y="168" font-family="{FONT}" font-size="13.5" font-weight="600" fill="#475569">Zero alternate calls across 992</text>

  <!-- Bottom Output: 4 Inaccessible (./.) -->
  <rect x="404" y="202" width="308" height="68" rx="14" fill="#FFF5F6" stroke="#BE123C" stroke-width="2"/>
  <rect x="416" y="210" width="78" height="52" rx="10" fill="#BE123C"/>
  <text x="455" y="248" text-anchor="middle" font-family="{FONT}" font-size="36" font-weight="800" fill="#FFFFFF">4</text>
  <text x="510" y="235" font-family="{FONT}" font-size="19" font-weight="800" fill="#9F1239">Inaccessible → Kept ./.</text>
  <text x="510" y="258" font-family="{FONT}" font-size="13.5" font-weight="600" fill="#64748B">Retained as missing (no blind guessing)</text>
</svg>
'''

# -------------------------------------------------------------------------
# 5. DEDICATED QR CARD (240 x 320 — Sized for 1/4th of Bottom Box)
# -------------------------------------------------------------------------
# Real functional vector QR code matrix encoding anonymous audit portal
qr = qrcode.QRCode(
    version=2,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=6,
    border=0,
)
qr.add_data("https://cvd-pgx-audit.netlify.app")
qr.make(fit=True)
matrix = qr.get_matrix()
n_cells = len(matrix)

qr_paths = []
cell_size = 148.0 / n_cells
for r in range(n_cells):
    for c in range(n_cells):
        if matrix[r][c]:
            x = 46 + c * cell_size
            y = 78 + r * cell_size
            qr_paths.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell_size:.2f}" height="{cell_size:.2f}" fill="#0B3D3E"/>')

SVG_G5 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 320" width="240" height="320">
  <defs>
    <linearGradient id="qr_hdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#072D2E"/><stop offset="100%" stop-color="#115E59"/>
    </linearGradient>
  </defs>

  <rect x="6" y="14" width="228" height="298" rx="18" fill="#0B3D3E" opacity="0.05"/>
  <rect x="6" y="8" width="228" height="304" rx="18" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="2"/>

  <!-- Header -->
  <path d="M 24 8 H 216 A 18 18 0 0 1 234 26 V 56 H 6 V 26 A 18 18 0 0 1 24 8 Z" fill="url(#qr_hdr)"/>
  <line x1="6" y1="56" x2="234" y2="56" stroke="#5EEAD4" stroke-width="1.6" opacity="0.5"/>
  <text x="120" y="38" text-anchor="middle" font-family="{FONT}" font-size="16.5" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">SCAN DEMO</text>

  <!-- QR Frame Container -->
  <rect x="36" y="68" width="168" height="168" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  {"".join(qr_paths)}

  <!-- Footer Captions -->
  <text x="120" y="258" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="800" fill="#0B3D3E">Interactive 3D Demo</text>
  <text x="120" y="278" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#64748B">&amp; Data Provenance Audit</text>
  <rect x="42" y="290" width="156" height="16" rx="8" fill="#F0FDFA"/>
  <text x="120" y="302" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="700" fill="#0D9488">AAVISHKAR COMPLIANT</text>
</svg>
'''

files = [
    ("center_01_dose_slope.svg", SVG_G1, 2000, 680, "center_01_dose_slope.png"),
    ("center_02_cohort_fingerprint.svg", SVG_G2, 2000, 520, "center_02_cohort_fingerprint.png"),
    ("center_03_panel_compression.svg", SVG_G3, 2000, 560, "center_03_panel_compression.png"),
    ("center_04_mask_sieve.svg", SVG_G4, 1480, 640, "center_04_mask_sieve.png"),
    ("center_05_qr_card.svg", SVG_G5, 480, 640, "center_05_qr_card.png"),
]

for fname, svg_str, _, _, _ in files:
    with open(os.path.join(OUT_DIR, fname), "w", encoding="utf-8") as f:
        f.write(svg_str)

PREVIEW_HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Center Column — 5 Standalone Modular Assets</title>
  <style>
    body {{ font-family: {FONT}; background: #E6F4F1; color: #0F172A; margin: 0; padding: 24px; display: flex; flex-direction: column; align-items: center; }}
    .bar {{ width: 100%; max-width: 1040px; display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; flex-wrap: wrap; gap: 12px; }}
    h1 {{ margin: 0 0 4px; font-size: 20px; color: #0B3D3E; }}
    p {{ margin: 0; font-size: 13px; color: #475569; }}
    .all-btn {{ background: #BE123C; color: #fff; padding: 10px 18px; border: none; border-radius: 8px; font-weight: 700; cursor: pointer; font-size: 13px; }}
    .all-btn:hover {{ background: #9F1239; }}
    .canvas-wrap {{ width: 100%; max-width: 1040px; display: flex; flex-direction: column; gap: 14px; }}
    .card {{ background: #fff; border: 1.5px dashed #99D5CE; border-radius: 14px; padding: 12px; display: flex; flex-direction: column; align-items: center; }}
    .card svg {{ width: 100%; height: auto; display: block; }}
    .bottom-split {{ display: grid; grid-template-columns: 3fr 1fr; gap: 14px; width: 100%; }}
    .dl-btn {{ margin-top: 8px; background: #0B3D3E; color: #fff; border: none; border-radius: 6px; padding: 7px 14px; font-size: 12px; font-weight: 700; cursor: pointer; }}
    .dl-btn:hover {{ background: #115E59; }}
  </style>
</head>
<body>
  <div class="bar">
    <div>
      <h1>Center Column — 5 Standalone Modular Graphics</h1>
      <p>Download individual 300-DPI transparent PNGs to drag and drop each visual into Canva at your own custom size.</p>
    </div>
    <button class="all-btn" onclick="downloadAll()">Download All 5 HD PNGs</button>
  </div>

  <div class="canvas-wrap">
    <div class="card" id="c1">
      {SVG_G1}
      <button class="dl-btn" onclick="exportOne('c1', 2000, 680, 'center_01_dose_slope.png')">Download Graphic 1 HD PNG (2000×680)</button>
    </div>
    <div class="card" id="c2">
      {SVG_G2}
      <button class="dl-btn" onclick="exportOne('c2', 2000, 520, 'center_02_cohort_fingerprint.png')">Download Graphic 2 HD PNG (2000×520)</button>
    </div>
    <div class="card" id="c3">
      {SVG_G3}
      <button class="dl-btn" onclick="exportOne('c3', 2000, 560, 'center_03_panel_compression.png')">Download Graphic 3 HD PNG (2000×560)</button>
    </div>
    <div class="bottom-split">
      <div class="card" id="c4">
        {SVG_G4}
        <button class="dl-btn" onclick="exportOne('c4', 1480, 640, 'center_04_mask_sieve.png')">Download Graphic 4 (3/4 Box) HD PNG (1480×640)</button>
      </div>
      <div class="card" id="c5">
        {SVG_G5}
        <button class="dl-btn" onclick="exportOne('c5', 480, 640, 'center_05_qr_card.png')">Download QR Card (1/4 Box) HD PNG (480×640)</button>
      </div>
    </div>
  </div>

  <script>
    function exportOne(id, w, h, fname) {{
      const svgEl = document.querySelector('#' + id + ' svg');
      const xml = new XMLSerializer().serializeToString(svgEl);
      const img = new Image();
      img.onload = () => {{
        const c = document.createElement('canvas');
        c.width = w; c.height = h;
        c.getContext('2d').drawImage(img, 0, 0, w, h);
        const a = document.createElement('a');
        a.download = fname;
        a.href = c.toDataURL('image/png');
        a.click();
      }};
      img.src = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(xml)));
    }}
    function downloadAll() {{
      const items = [
        ['c1', 2000, 680, 'center_01_dose_slope.png'],
        ['c2', 2000, 520, 'center_02_cohort_fingerprint.png'],
        ['c3', 2000, 560, 'center_03_panel_compression.png'],
        ['c4', 1480, 640, 'center_04_mask_sieve.png'],
        ['c5', 480, 640, 'center_05_qr_card.png']
      ];
      items.forEach((it, idx) => {{
        setTimeout(() => exportOne(it[0], it[1], it[2], it[3]), idx * 400);
      }});
    }}
  </script>
</body>
</html>
'''

html_path = os.path.join(OUT_DIR, "preview_modular.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(PREVIEW_HTML)
print(f"[SUCCESS] Modular Center Graphics ready -> {html_path}")
