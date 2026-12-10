#!/usr/bin/env python3
"""
scripts/ext09e_center_results_stack.py
Generates 2 tall, poster-scale Center Column Results cards (1000x760 SVG each ->
2000x1520 300-DPI transparent PNGs) designed to stack vertically across the
height of the Intro + Methodology boxes in Canva.
- Zero-overlap oversized typography for 6-foot readability.
- Completely empty track for 0.00% GIH bar.
- Includes live zoomed-out vertical stack preview in Chrome.
"""

import os

OUT_DIR = "results/extension/poster_assets/center_results_v1"
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Roboto, Arial, sans-serif"

# =========================================================================
# FIGURE 1 (TOP CARD): DOSE-STRATIFIED ALERTS & REGIONAL DIVERGENCE
# =========================================================================
SVG_FIG1 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 760" width="1000" height="760">
  <defs>
    <linearGradient id="f1_hdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#072D2E"/>
      <stop offset="100%" stop-color="#115E59"/>
    </linearGradient>
    <linearGradient id="f1_crim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#9F1239"/>
      <stop offset="55%" stop-color="#BE123C"/>
      <stop offset="100%" stop-color="#E11D48"/>
    </linearGradient>
    <linearGradient id="f1_slate" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#64748B"/>
      <stop offset="100%" stop-color="#94A3B8"/>
    </linearGradient>
    <linearGradient id="f1_teal" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F766E"/>
      <stop offset="100%" stop-color="#14B8A6"/>
    </linearGradient>
    <linearGradient id="f1_track" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#DDE5ED"/>
      <stop offset="100%" stop-color="#F1F5F9"/>
    </linearGradient>
    <linearGradient id="f1_foot" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFF5F6"/>
      <stop offset="100%" stop-color="#FFE4E6"/>
    </linearGradient>
  </defs>

  <!-- Soft layered elevation shadow -->
  <rect x="14" y="24" width="972" height="722" rx="22" fill="#0B3D3E" opacity="0.04"/>
  <rect x="14" y="19" width="972" height="722" rx="22" fill="#0B3D3E" opacity="0.05"/>
  <rect x="14" y="15" width="972" height="722" rx="22" fill="#0B3D3E" opacity="0.07"/>

  <!-- Card Body -->
  <rect x="14" y="10" width="972" height="726" rx="22" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="2"/>

  <!-- Flush Gradient Header -->
  <path d="M 36 10 H 964 A 22 22 0 0 1 986 32 V 86 H 14 V 32 A 22 22 0 0 1 36 10 Z" fill="url(#f1_hdr)"/>
  <line x1="14" y1="86" x2="986" y2="86" stroke="#5EEAD4" stroke-width="2" opacity="0.5"/>

  <!-- Header Icon: Rising Bar Chart -->
  <circle cx="58" cy="48" r="20" fill="#FFFFFF" opacity="0.14"/>
  <rect x="46" y="49" width="6" height="10" rx="1.5" fill="#99F6E4"/>
  <rect x="55" y="42" width="6" height="17" rx="1.5" fill="#5EEAD4"/>
  <rect x="64" y="34" width="6" height="25" rx="1.5" fill="#FDA4AF"/>

  <text x="92" y="57" font-family="{FONT}" font-size="25" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">FIG 1. DOSE-STRATIFIED ALERTS &amp; REGIONAL DIVERGENCE</text>

  <!-- ================================================================= -->
  <!-- TOP PANEL: ATORVASTATIN DOSE TITRATION (40 mg -> 80 mg)           -->
  <!-- ================================================================= -->
  <text x="44" y="130" font-family="{FONT}" font-size="23" font-weight="800" fill="#0B3D3E">A. Dual Clopidogrel + Atorvastatin Alerts (SAS, N = 431)</text>
  <line x1="44" y1="144" x2="956" y2="144" stroke="#E2E8F0" stroke-width="1.6"/>

  <!-- 40 mg Row -->
  <rect x="44" y="168" width="150" height="52" rx="12" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.6"/>
  <text x="119" y="202" text-anchor="middle" font-family="{FONT}" font-size="24" font-weight="800" fill="#334155">40 mg</text>

  <rect x="214" y="173" width="440" height="42" rx="21" fill="url(#f1_track)" stroke="#CBD5E1" stroke-width="1.3"/>
  <!-- 0.46% / 6.0% * 440 = 34 px -->
  <rect x="214" y="173" width="34" height="42" rx="17" fill="url(#f1_slate)"/>
  <text x="676" y="206" font-family="{FONT}" font-size="40" font-weight="800" fill="#475569">0.46%</text>
  <text x="816" y="203" font-family="{FONT}" font-size="22" font-weight="700" fill="#64748B">(2 / 431)</text>

  <!-- 80 mg Row -->
  <rect x="44" y="242" width="150" height="52" rx="12" fill="#FFF1F2" stroke="#FDA4AF" stroke-width="1.8"/>
  <text x="119" y="276" text-anchor="middle" font-family="{FONT}" font-size="24" font-weight="800" fill="#BE123C">80 mg</text>

  <rect x="214" y="247" width="440" height="42" rx="21" fill="url(#f1_track)" stroke="#CBD5E1" stroke-width="1.3"/>
  <!-- 4.87% / 6.0% * 440 = 357 px -->
  <rect x="214" y="247" width="357" height="42" rx="21" fill="url(#f1_crim)"/>
  <rect x="224" y="252" width="337" height="10" rx="5" fill="#FFFFFF" opacity="0.25"/>
  <text x="676" y="280" font-family="{FONT}" font-size="40" font-weight="800" fill="#BE123C">4.87%</text>
  <text x="816" y="277" font-family="{FONT}" font-size="22" font-weight="700" fill="#9F1239">(21 / 431)</text>

  <!-- Prominent 10.5x Jump Badge -->
  <rect x="214" y="314" width="742" height="58" rx="14" fill="url(#f1_foot)" stroke="#FDA4AF" stroke-width="1.6"/>
  <rect x="214" y="314" width="10" height="58" rx="5" fill="#BE123C"/>
  <text x="244" y="352" font-family="{FONT}" font-size="26" font-weight="800" fill="#BE123C">10.5× Alert Jump</text>
  <text x="488" y="351" font-family="{FONT}" font-size="22" font-weight="700" fill="#0F172A">Same DNA · CPIC dose rules (<tspan font-style="italic">p</tspan> = 5.38 × 10⁻⁵)</text>

  <!-- Section Divider -->
  <line x1="44" y1="400" x2="956" y2="400" stroke="#CBD5E1" stroke-width="1.8" stroke-dasharray="6 4"/>

  <!-- ================================================================= -->
  <!-- BOTTOM PANEL: REGIONAL SOUTH ASIAN DIVERGENCE (80 mg)             -->
  <!-- ================================================================= -->
  <text x="44" y="446" font-family="{FONT}" font-size="23" font-weight="800" fill="#0B3D3E">B. Unpooled Regional Divergence at 80 mg Atorvastatin</text>
  <line x1="44" y1="460" x2="956" y2="460" stroke="#E2E8F0" stroke-width="1.6"/>

  <!-- Telugu (ITU) Row: 7.87% -->
  <rect x="44" y="484" width="190" height="52" rx="12" fill="#CCFBF1" stroke="#0D9488" stroke-width="1.8"/>
  <text x="139" y="518" text-anchor="middle" font-family="{FONT}" font-size="23" font-weight="800" fill="#0B3D3E">Telugu (ITU)</text>

  <rect x="254" y="489" width="440" height="42" rx="21" fill="url(#f1_track)" stroke="#CBD5E1" stroke-width="1.3"/>
  <!-- 7.87% / 9.0% * 440 = 385 px -->
  <rect x="254" y="489" width="385" height="42" rx="21" fill="url(#f1_teal)"/>
  <rect x="264" y="494" width="365" height="10" rx="5" fill="#FFFFFF" opacity="0.25"/>
  <text x="716" y="523" font-family="{FONT}" font-size="42" font-weight="800" fill="#0F766E">7.87%</text>

  <!-- Gujarati (GIH) Row: 0.00% (COMPLETELY EMPTY TRACK) -->
  <rect x="44" y="558" width="190" height="52" rx="12" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.6"/>
  <text x="139" y="592" text-anchor="middle" font-family="{FONT}" font-size="23" font-weight="800" fill="#475569">Gujarati (GIH)</text>

  <!-- 100% Empty Track -->
  <rect x="254" y="563" width="440" height="42" rx="21" fill="url(#f1_track)" stroke="#CBD5E1" stroke-width="1.3"/>
  <text x="716" y="597" font-family="{FONT}" font-size="42" font-weight="800" fill="#475569">0.00%</text>

  <!-- Bottom Significance Takeaway Bar -->
  <rect x="44" y="638" width="912" height="68" rx="14" fill="#F0FDFA" stroke="#5EEAD4" stroke-width="1.6"/>
  <rect x="44" y="638" width="10" height="68" rx="5" fill="#0D9488"/>
  <text x="74" y="681" font-family="{FONT}" font-size="23" font-weight="800" fill="#0B3D3E">Significant sub-ancestry gap (<tspan font-style="italic">p</tspan> = 0.0139) — pooled SAS pipelines mask regional risk.</text>
</svg>
'''

# =========================================================================
# FIGURE 2 (BOTTOM CARD): MASK AUDIT & 4-MARKER PANEL PARITY
# =========================================================================
SVG_FIG2 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 760" width="1000" height="760">
  <defs>
    <linearGradient id="f2_hdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0D4F4F"/>
      <stop offset="100%" stop-color="#0D9488"/>
    </linearGradient>
    <linearGradient id="f2_dark" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#083233"/>
      <stop offset="100%" stop-color="#115E59"/>
    </linearGradient>
    <linearGradient id="f2_teal" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F766E"/>
      <stop offset="100%" stop-color="#14B8A6"/>
    </linearGradient>
    <linearGradient id="f2_slate" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#64748B"/>
      <stop offset="100%" stop-color="#94A3B8"/>
    </linearGradient>
    <linearGradient id="f2_track" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#DDE5ED"/>
      <stop offset="100%" stop-color="#F1F5F9"/>
    </linearGradient>
  </defs>

  <!-- Soft layered elevation shadow -->
  <rect x="14" y="24" width="972" height="722" rx="22" fill="#0B3D3E" opacity="0.04"/>
  <rect x="14" y="19" width="972" height="722" rx="22" fill="#0B3D3E" opacity="0.05"/>
  <rect x="14" y="15" width="972" height="722" rx="22" fill="#0B3D3E" opacity="0.07"/>

  <!-- Card Body -->
  <rect x="14" y="10" width="972" height="726" rx="22" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="2"/>

  <!-- Flush Gradient Header -->
  <path d="M 36 10 H 964 A 22 22 0 0 1 986 32 V 86 H 14 V 32 A 22 22 0 0 1 36 10 Z" fill="url(#f2_hdr)"/>
  <line x1="14" y1="86" x2="986" y2="86" stroke="#99F6E4" stroke-width="2" opacity="0.6"/>

  <!-- Header Icon: Funnel + Check -->
  <circle cx="58" cy="48" r="20" fill="#FFFFFF" opacity="0.16"/>
  <polygon points="46,38 70,38 61,50 61,59 55,59 55,50" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linejoin="round"/>

  <text x="92" y="57" font-family="{FONT}" font-size="25" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">FIG 2. MASK-VERIFIED CALLING &amp; 4-MARKER PANEL PARITY</text>

  <!-- ================================================================= -->
  <!-- TOP PANEL: SLCO1B1 CALLING COMPLETENESS (MODE 1 vs MODE 2)        -->
  <!-- ================================================================= -->
  <text x="44" y="130" font-family="{FONT}" font-size="23" font-weight="800" fill="#0B3D3E">A. Unambiguous <tspan font-style="italic">SLCO1B1</tspan> Calling Recovery (GRCh38 Mask)</text>
  <line x1="44" y1="144" x2="956" y2="144" stroke="#E2E8F0" stroke-width="1.6"/>

  <!-- Mode 1: Variant-Only (32.9%) -->
  <rect x="44" y="168" width="210" height="50" rx="12" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.6"/>
  <text x="149" y="201" text-anchor="middle" font-family="{FONT}" font-size="22" font-weight="800" fill="#475569">Variant-Only</text>

  <rect x="274" y="173" width="460" height="40" rx="20" fill="url(#f2_track)" stroke="#CBD5E1" stroke-width="1.3"/>
  <!-- 32.9% of 460 = 151 px -->
  <rect x="274" y="173" width="151" height="40" rx="20" fill="url(#f2_slate)"/>
  <rect x="282" y="178" width="135" height="9" rx="4.5" fill="#FFFFFF" opacity="0.25"/>
  <text x="756" y="206" font-family="{FONT}" font-size="40" font-weight="800" fill="#475569">32.9%</text>

  <!-- Mode 2: Mask-Verified (98.2%) -->
  <rect x="44" y="236" width="210" height="50" rx="12" fill="#CCFBF1" stroke="#0D9488" stroke-width="1.8"/>
  <text x="149" y="269" text-anchor="middle" font-family="{FONT}" font-size="22" font-weight="800" fill="#0B3D3E">Mask-Verified</text>

  <rect x="274" y="241" width="460" height="40" rx="20" fill="url(#f2_track)" stroke="#CBD5E1" stroke-width="1.3"/>
  <!-- 98.2% of 460 = 452 px -->
  <rect x="274" y="241" width="452" height="40" rx="20" fill="url(#f2_teal)"/>
  <rect x="284" y="246" width="432" height="10" rx="5" fill="#FFFFFF" opacity="0.25"/>
  <text x="756" y="274" font-family="{FONT}" font-size="40" font-weight="800" fill="#0F766E">98.2%</text>

  <!-- Section Divider -->
  <line x1="44" y1="318" x2="956" y2="318" stroke="#CBD5E1" stroke-width="1.8" stroke-dasharray="6 4"/>

  <!-- ================================================================= -->
  <!-- BOTTOM PANEL: 4-MARKER PANEL vs 5-MARKER COMPARATOR               -->
  <!-- ================================================================= -->
  <text x="44" y="362" font-family="{FONT}" font-size="23" font-weight="800" fill="#0B3D3E">B. Actionability Concordance: 4-Marker vs. 5-Marker Panel</text>
  <line x1="44" y1="376" x2="956" y2="376" stroke="#E2E8F0" stroke-width="1.6"/>

  <!-- Clean Inline Legend -->
  <rect x="44" y="394" width="24" height="24" rx="6" fill="url(#f2_dark)"/>
  <text x="78" y="414" font-family="{FONT}" font-size="21" font-weight="800" fill="#0B3D3E">4-Marker Panel (Ours)</text>
  <rect x="366" y="394" width="24" height="24" rx="6" fill="url(#f2_slate)"/>
  <text x="400" y="414" font-family="{FONT}" font-size="21" font-weight="700" fill="#475569">5-Marker Comparator</text>

  <!-- SAS Group -->
  <rect x="44" y="444" width="110" height="88" rx="14" fill="#F0FDFA" stroke="#0D9488" stroke-width="1.8"/>
  <text x="99" y="497" text-anchor="middle" font-family="{FONT}" font-size="28" font-weight="800" fill="#0B3D3E">SAS</text>

  <!-- SAS 4-marker (80.91%) -->
  <rect x="174" y="446" width="560" height="36" rx="18" fill="url(#f2_track)" stroke="#CBD5E1" stroke-width="1.2"/>
  <rect x="174" y="446" width="453" height="36" rx="18" fill="url(#f2_dark)"/>
  <rect x="184" y="451" width="433" height="8" rx="4" fill="#FFFFFF" opacity="0.22"/>
  <text x="756" y="476" font-family="{FONT}" font-size="34" font-weight="800" fill="#0B3D3E">80.91%</text>

  <!-- SAS 5-marker (80.98%) -->
  <rect x="174" y="494" width="560" height="36" rx="18" fill="url(#f2_track)" stroke="#CBD5E1" stroke-width="1.2"/>
  <rect x="174" y="494" width="454" height="36" rx="18" fill="url(#f2_slate)"/>
  <rect x="184" y="499" width="434" height="8" rx="4" fill="#FFFFFF" opacity="0.22"/>
  <text x="756" y="524" font-family="{FONT}" font-size="32" font-weight="700" fill="#475569">80.98%</text>

  <!-- EUR Group -->
  <rect x="44" y="556" width="110" height="88" rx="14" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.6"/>
  <text x="99" y="609" text-anchor="middle" font-family="{FONT}" font-size="28" font-weight="800" fill="#475569">EUR</text>

  <!-- EUR 4-marker (90.19%) -->
  <rect x="174" y="558" width="560" height="36" rx="18" fill="url(#f2_track)" stroke="#CBD5E1" stroke-width="1.2"/>
  <rect x="174" y="558" width="505" height="36" rx="18" fill="url(#f2_dark)"/>
  <rect x="184" y="563" width="485" height="8" rx="4" fill="#FFFFFF" opacity="0.22"/>
  <text x="756" y="588" font-family="{FONT}" font-size="34" font-weight="800" fill="#0B3D3E">90.19%</text>

  <!-- EUR 5-marker (90.39%) -->
  <rect x="174" y="606" width="560" height="36" rx="18" fill="url(#f2_track)" stroke="#CBD5E1" stroke-width="1.2"/>
  <rect x="174" y="606" width="506" height="36" rx="18" fill="url(#f2_slate)"/>
  <rect x="184" y="611" width="486" height="8" rx="4" fill="#FFFFFF" opacity="0.22"/>
  <text x="756" y="636" font-family="{FONT}" font-size="32" font-weight="700" fill="#475569">90.39%</text>

  <!-- Bottom Validation Takeaway Pill -->
  <rect x="44" y="662" width="912" height="54" rx="14" fill="#0B3D3E"/>
  <text x="500" y="697" text-anchor="middle" font-family="{FONT}" font-size="22.5" font-weight="800" fill="#FFFFFF">20% Leaner Panel · Concordance Parity · Leak-Free 5-Fold LOCO (J = 0.87)</text>
</svg>
'''

with open(os.path.join(OUT_DIR, "fig1_dose_and_cohort.svg"), "w", encoding="utf-8") as f:
    f.write(SVG_FIG1)
with open(os.path.join(OUT_DIR, "fig2_mask_and_panel.svg"), "w", encoding="utf-8") as f:
    f.write(SVG_FIG2)

PREVIEW_HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Center Column Results — Vertical Stack (HD Export)</title>
  <style>
    body {{
      font-family: {FONT};
      background: #E6F4F1;
      color: #0F172A;
      margin: 0;
      padding: 24px;
      display: flex;
      flex-direction: column;
      align-items: center;
    }}
    .top {{
      width: 100%;
      max-width: 1120px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 18px;
      flex-wrap: wrap;
      gap: 12px;
    }}
    h1 {{ margin: 0 0 4px; font-size: 20px; color: #0B3D3E; }}
    p {{ margin: 0; font-size: 13px; color: #475569; }}
    .btns {{ display: flex; gap: 10px; flex-wrap: wrap; }}
    button {{
      border: none;
      border-radius: 8px;
      padding: 10px 16px;
      font-weight: 700;
      font-size: 13px;
      cursor: pointer;
    }}
    .b1 {{ background: #0B3D3E; color: #fff; }}
    .b1:hover {{ background: #115E59; }}
    .b2 {{ background: #BE123C; color: #fff; }}
    .b2:hover {{ background: #9F1239; }}
    .layout {{
      display: grid;
      grid-template-columns: 1fr 310px;
      gap: 22px;
      width: 100%;
      max-width: 1120px;
      align-items: start;
    }}
    .main-stack {{
      display: flex;
      flex-direction: column;
      gap: 18px;
    }}
    .card {{
      background: #fff;
      border: 1.5px dashed #99D5CE;
      border-radius: 14px;
      padding: 12px;
    }}
    .card svg {{ width: 100%; height: auto; display: block; }}
    .mini-stack {{
      background: #FFFFFF;
      border: 1.5px solid #B8DBD7;
      border-radius: 14px;
      padding: 12px;
      position: sticky;
      top: 20px;
    }}
    .mini-stack h3 {{
      margin: 0 0 10px;
      font-size: 12px;
      color: #0B3D3E;
      text-align: center;
      letter-spacing: 0.5px;
    }}
    .mini-stack svg {{ width: 100%; height: auto; display: block; margin-bottom: 10px; }}
  </style>
</head>
<body>
  <div class="top">
    <div>
      <h1>Center Column Results — 2-Card Vertical Stack</h1>
      <p>Download both as <strong>2000×1520 Transparent HD PNGs</strong> (locked fonts) or as a single combined vertical stack PNG.</p>
    </div>
    <div class="btns">
      <button class="b1" onclick="exportOne('fig1', 'poster_center_fig1_dose_cohort.png')">Download Fig 1 PNG</button>
      <button class="b1" onclick="exportOne('fig2', 'poster_center_fig2_mask_panel.png')">Download Fig 2 PNG</button>
      <button class="b2" onclick="exportCombined()">Download Combined Vertical Stack PNG</button>
    </div>
  </div>

  <div class="layout">
    <div class="main-stack">
      <div class="card" id="fig1">{SVG_FIG1}</div>
      <div class="card" id="fig2">{SVG_FIG2}</div>
    </div>
    <div class="mini-stack">
      <h3>ZOOMED-OUT CANVA COLUMN PREVIEW</h3>
      {SVG_FIG1}
      {SVG_FIG2}
    </div>
  </div>

  <script>
    function svgToImg(svgEl, cb) {{
      const xml = new XMLSerializer().serializeToString(svgEl);
      const b64 = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(xml)));
      const img = new Image();
      img.onload = () => cb(img);
      img.src = b64;
    }}
    function exportOne(id, filename) {{
      const svgEl = document.querySelector('#' + id + ' svg');
      svgToImg(svgEl, (img) => {{
        const c = document.createElement('canvas');
        c.width = 2000; c.height = 1520;
        const ctx = c.getContext('2d');
        ctx.drawImage(img, 0, 0, 2000, 1520);
        const a = document.createElement('a');
        a.download = filename;
        a.href = c.toDataURL('image/png');
        a.click();
      }});
    }}
    function exportCombined() {{
      const s1 = document.querySelector('#fig1 svg');
      const s2 = document.querySelector('#fig2 svg');
      svgToImg(s1, (img1) => {{
        svgToImg(s2, (img2) => {{
          const c = document.createElement('canvas');
          c.width = 2000; c.height = 3100;
          const ctx = c.getContext('2d');
          ctx.drawImage(img1, 0, 0, 2000, 1520);
          ctx.drawImage(img2, 0, 1580, 2000, 1520);
          const a = document.createElement('a');
          a.download = 'poster_center_results_vertical_stack.png';
          a.href = c.toDataURL('image/png');
          a.click();
        }});
      }});
    }}
  </script>
</body>
</html>
'''

html_path = os.path.join(OUT_DIR, "preview_and_export.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(PREVIEW_HTML)

print(f"[SUCCESS] Center Results Stack preview ready -> {html_path}")
