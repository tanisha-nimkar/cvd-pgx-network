#!/usr/bin/env python3
"""
scripts/ext09f_center_card2_compression_mask.py
Center Column Card 2 (Bottom Box):
- Top Half: 4-Marker vs 5-Marker Compression Trade-Off Strips (-0.07 pp)
- Bottom Half: 34-Site GRCh38 Strict Mask Branching Decision Gate (30 vs 4)
Zero loading bars. Exports locked 2000x1520 transparent HD PNG via Chrome.
"""

import os

OUT_DIR = "results/extension/poster_assets/center_results_v2"
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Roboto, Arial, sans-serif"

SVG_CARD2 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 760" width="1000" height="760">
  <defs>
    <linearGradient id="c2_hdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0D4F4F"/>
      <stop offset="100%" stop-color="#0D9488"/>
    </linearGradient>
    <linearGradient id="c2_dark" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#115E59"/>
      <stop offset="100%" stop-color="#083233"/>
    </linearGradient>
    <linearGradient id="c2_teal" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#14B8A6"/>
      <stop offset="100%" stop-color="#0F766E"/>
    </linearGradient>
    <linearGradient id="c2_slate" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#94A3B8"/>
      <stop offset="100%" stop-color="#64748B"/>
    </linearGradient>
    <linearGradient id="c2_crim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#E11D48"/>
      <stop offset="100%" stop-color="#9F1239"/>
    </linearGradient>
    <marker id="c2_arr_teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/>
    </marker>
    <marker id="c2_arr_crim" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#BE123C"/>
    </marker>
    <marker id="c2_arr_dark" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0B3D3E"/>
    </marker>
  </defs>

  <!-- Layered elevation shadow -->
  <rect x="14" y="24" width="972" height="722" rx="22" fill="#0B3D3E" opacity="0.04"/>
  <rect x="14" y="19" width="972" height="722" rx="22" fill="#0B3D3E" opacity="0.05"/>
  <rect x="14" y="15" width="972" height="722" rx="22" fill="#0B3D3E" opacity="0.07"/>

  <!-- Card frame -->
  <rect x="14" y="10" width="972" height="726" rx="22" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="2"/>

  <!-- Flush Gradient Header -->
  <path d="M 36 10 H 964 A 22 22 0 0 1 986 32 V 86 H 14 V 32 A 22 22 0 0 1 36 10 Z" fill="url(#c2_hdr)"/>
  <line x1="14" y1="86" x2="986" y2="86" stroke="#99F6E4" stroke-width="2" opacity="0.6"/>

  <!-- Header Icon: 4-Square Grid -->
  <circle cx="58" cy="48" r="20" fill="#FFFFFF" opacity="0.16"/>
  <rect x="47" y="37" width="9" height="9" rx="2" fill="#FFFFFF"/>
  <rect x="60" y="37" width="9" height="9" rx="2" fill="#99F6E4"/>
  <rect x="47" y="50" width="9" height="9" rx="2" fill="#99F6E4"/>
  <rect x="60" y="50" width="9" height="9" rx="2" fill="#FFFFFF"/>

  <text x="92" y="57" font-family="{FONT}" font-size="24.5" font-weight="800" fill="#FFFFFF" letter-spacing="0.4">FIG 2. PANEL COMPRESSION &amp; MASK DECISION AUDIT</text>

  <!-- ================================================================= -->
  <!-- PANEL A: 4-MARKER vs 5-MARKER COMPRESSION TRADE-OFF STRIPS        -->
  <!-- ================================================================= -->
  <text x="44" y="128" font-family="{FONT}" font-size="22.5" font-weight="800" fill="#0B3D3E">A. Marker Compression Trade-Off (SAS Actionability Concordance)</text>
  <line x1="44" y1="142" x2="956" y2="142" stroke="#E2E8F0" stroke-width="1.6"/>

  <!-- Row 1: 5-Marker Comparator -->
  <rect x="44" y="168" width="228" height="62" rx="12" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.6"/>
  <text x="158" y="196" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="800" fill="#334155">5-Marker Panel</text>
  <text x="158" y="218" text-anchor="middle" font-family="{FONT}" font-size="15.5" font-weight="700" fill="#64748B">Comparator</text>

  <!-- 5 Conceptual Marker Blocks (Slate) -->
  <rect x="290" y="173" width="56" height="52" rx="10" fill="url(#c2_slate)"/>
  <rect x="356" y="173" width="56" height="52" rx="10" fill="url(#c2_slate)"/>
  <rect x="422" y="173" width="56" height="52" rx="10" fill="url(#c2_slate)"/>
  <rect x="488" y="173" width="56" height="52" rx="10" fill="url(#c2_slate)"/>
  <rect x="554" y="173" width="56" height="52" rx="10" fill="url(#c2_slate)"/>
  <!-- Gloss highlights -->
  <rect x="296" y="178" width="44" height="8" rx="4" fill="#FFFFFF" opacity="0.25"/>
  <rect x="362" y="178" width="44" height="8" rx="4" fill="#FFFFFF" opacity="0.25"/>
  <rect x="428" y="178" width="44" height="8" rx="4" fill="#FFFFFF" opacity="0.25"/>
  <rect x="494" y="178" width="44" height="8" rx="4" fill="#FFFFFF" opacity="0.25"/>
  <rect x="560" y="178" width="44" height="8" rx="4" fill="#FFFFFF" opacity="0.25"/>

  <text x="634" y="212" font-family="{FONT}" font-size="38" font-weight="800" fill="#475569">80.98%</text>

  <!-- Row 2: Reduced 4-Marker Panel -->
  <rect x="44" y="248" width="228" height="62" rx="12" fill="#CCFBF1" stroke="#0D9488" stroke-width="1.8"/>
  <text x="158" y="276" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="800" fill="#0B3D3E">4-Marker Panel</text>
  <text x="158" y="298" text-anchor="middle" font-family="{FONT}" font-size="15.5" font-weight="700" fill="#0F766E">Reduced (Ours)</text>

  <!-- 4 Active Marker Blocks (Teal) + 1 Ghosted Dropped Slot -->
  <rect x="290" y="253" width="56" height="52" rx="10" fill="url(#c2_dark)"/>
  <rect x="356" y="253" width="56" height="52" rx="10" fill="url(#c2_dark)"/>
  <rect x="422" y="253" width="56" height="52" rx="10" fill="url(#c2_teal)"/>
  <rect x="488" y="253" width="56" height="52" rx="10" fill="url(#c2_teal)"/>
  <rect x="296" y="258" width="44" height="8" rx="4" fill="#FFFFFF" opacity="0.22"/>
  <rect x="362" y="258" width="44" height="8" rx="4" fill="#FFFFFF" opacity="0.22"/>
  <rect x="428" y="258" width="44" height="8" rx="4" fill="#FFFFFF" opacity="0.22"/>
  <rect x="494" y="258" width="44" height="8" rx="4" fill="#FFFFFF" opacity="0.22"/>

  <!-- Dropped 5th slot -->
  <rect x="554" y="253" width="56" height="52" rx="10" fill="#F8FAFC" stroke="#94A3B8" stroke-width="2" stroke-dasharray="6 4"/>
  <text x="582" y="286" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="800" fill="#94A3B8">−1</text>

  <text x="634" y="292" font-family="{FONT}" font-size="38" font-weight="800" fill="#0B3D3E">80.91%</text>

  <!-- Right-hand Difference Bracket + Callout Pill -->
  <path d="M 784 198 H 800 V 280 H 784" fill="none" stroke="#0D9488" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="800" y1="239" x2="816" y2="239" stroke="#0D9488" stroke-width="2.6"/>
  <rect x="816" y="203" width="140" height="72" rx="14" fill="#F0FDFA" stroke="#0D9488" stroke-width="2"/>
  <text x="886" y="237" text-anchor="middle" font-family="{FONT}" font-size="27" font-weight="800" fill="#0B3D3E">−0.07 pp</text>
  <text x="886" y="261" text-anchor="middle" font-family="{FONT}" font-size="15.5" font-weight="700" fill="#0F766E">Parity</text>

  <!-- Variant Key + LOCO Footer Strip -->
  <rect x="44" y="330" width="912" height="50" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.4"/>
  <text x="64" y="362" font-family="{FONT}" font-size="18" font-weight="700" fill="#334155">
    <tspan font-weight="800" fill="#0B3D3E">4-Marker Key:</tspan> <tspan font-style="italic">CYP2C19</tspan> *2, *3 · <tspan font-style="italic">SLCO1B1</tspan> *5 · <tspan font-style="italic">ABCG2</tspan> Q141K
  </text>
  <rect x="698" y="338" width="246" height="34" rx="17" fill="#0B3D3E"/>
  <text x="821" y="361" text-anchor="middle" font-family="{FONT}" font-size="17" font-weight="800" fill="#FFFFFF">5-Fold LOCO · J = 0.87</text>

  <!-- Section Divider -->
  <line x1="44" y1="404" x2="956" y2="404" stroke="#CBD5E1" stroke-width="1.8" stroke-dasharray="6 4"/>

  <!-- ================================================================= -->
  <!-- PANEL B: ACCESSIBILITY-MASK BRANCHING DECISION GATE               -->
  <!-- ================================================================= -->
  <text x="44" y="444" font-family="{FONT}" font-size="22.5" font-weight="800" fill="#0B3D3E">B. Accessibility-Mask Quality Control Decision Gate</text>
  <line x1="44" y1="458" x2="956" y2="458" stroke="#E2E8F0" stroke-width="1.6"/>

  <!-- Input Box: 34 Missing Core Sites -->
  <rect x="230" y="476" width="540" height="48" rx="12" fill="#F1F5F9" stroke="#64748B" stroke-width="1.8"/>
  <text x="500" y="508" text-anchor="middle" font-family="{FONT}" font-size="22" font-weight="800" fill="#0F172A">34 Missing PharmCAT Core Sites</text>

  <!-- Down Arrow to Decision Gate -->
  <line x1="500" y1="524" x2="500" y2="544" stroke="#0B3D3E" stroke-width="2.6" marker-end="url(#c2_arr_dark)"/>

  <!-- Decision Gate Pill -->
  <rect x="256" y="548" width="488" height="42" rx="21" fill="url(#c2_dark)"/>
  <text x="500" y="576" text-anchor="middle" font-family="{FONT}" font-size="19.5" font-weight="800" fill="#FFFFFF">Checked Against GRCh38 Strict Accessibility Mask</text>

  <!-- Branching Orthogonal Connectors -->
  <path d="M 380 590 V 604 H 265 V 620" fill="none" stroke="#0F766E" stroke-width="2.8" marker-end="url(#c2_arr_teal)"/>
  <path d="M 620 590 V 604 H 735 V 620" fill="none" stroke="#BE123C" stroke-width="2.8" marker-end="url(#c2_arr_crim)"/>

  <!-- Left Outcome Card: 30 Accessible -->
  <rect x="44" y="626" width="442" height="92" rx="16" fill="#F0FDFA" stroke="#0D9488" stroke-width="2"/>
  <rect x="58" y="640" width="76" height="64" rx="12" fill="url(#c2_teal)"/>
  <text x="96" y="685" text-anchor="middle" font-family="{FONT}" font-size="38" font-weight="800" fill="#FFFFFF">30</text>
  <text x="152" y="661" font-family="{FONT}" font-size="21.5" font-weight="800" fill="#0B3D3E">Accessible → Assigned 0|0</text>
  <text x="152" y="688" font-family="{FONT}" font-size="18.5" font-weight="700" fill="#0F766E"><tspan font-style="italic">SLCO1B1</tspan> calling: 32.9% → 98.2%</text>
  <text x="152" y="709" font-family="{FONT}" font-size="15.5" font-weight="600" fill="#475569">Zero alternate calls across 992 genomes</text>

  <!-- Right Outcome Card: 4 Inaccessible -->
  <rect x="514" y="626" width="442" height="92" rx="16" fill="#FFF5F6" stroke="#BE123C" stroke-width="2"/>
  <rect x="528" y="640" width="76" height="64" rx="12" fill="url(#c2_crim)"/>
  <text x="566" y="685" text-anchor="middle" font-family="{FONT}" font-size="38" font-weight="800" fill="#FFFFFF">4</text>
  <text x="622" y="661" font-family="{FONT}" font-size="21.5" font-weight="800" fill="#9F1239">Inaccessible → Kept ./.</text>
  <text x="622" y="688" font-family="{FONT}" font-size="18.5" font-weight="700" fill="#BE123C">Retained as missing no-calls</text>
  <text x="622" y="709" font-family="{FONT}" font-size="15.5" font-weight="600" fill="#475569">Prevents blind genotype imputation</text>
</svg>
'''

svg_path = os.path.join(OUT_DIR, "poster_center_card2_compression_mask.svg")
with open(svg_path, "w", encoding="utf-8") as f:
    f.write(SVG_CARD2)

PREVIEW_HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Center Card 2 — Compression Strips &amp; Mask Decision Gate</title>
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
      <h1>Center Card 2 — Panel Compression Strips &amp; Mask Decision Gate</h1>
      <p>Export as <strong>2000×1520 Transparent HD PNG</strong> so fonts stay locked in Canva.</p>
    </div>
    <button onclick="exportPng()">Download Transparent HD PNG (2000×1520)</button>
  </div>
  <div class="stage" id="wrap">{SVG_CARD2}</div>
  <script>
    function exportPng() {{
      const xml = new XMLSerializer().serializeToString(document.querySelector('#wrap svg'));
      const img = new Image();
      img.onload = () => {{
        const c = document.createElement('canvas');
        c.width = 2000; c.height = 1520;
        c.getContext('2d').drawImage(img, 0, 0, 2000, 1520);
        const a = document.createElement('a');
        a.download = 'poster_center_card2_compression_mask.png';
        a.href = c.toDataURL('image/png');
        a.click();
      }};
      img.src = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(xml)));
    }}
  </script>
</body>
</html>
'''

html_path = os.path.join(OUT_DIR, "preview_card2.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(PREVIEW_HTML)
print(f"[SUCCESS] Card 2 ready -> {html_path}")
