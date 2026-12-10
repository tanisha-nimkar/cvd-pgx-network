#!/usr/bin/env python3
"""
scripts/ext09d_discussion_gap_strip_v4.py
High-legibility, poster-scale Gap Analysis & Phase Resilience Strip (1200x440 SVG -> 2400x880 HD PNG).
- Nearly 2x larger fonts & bars for 6-foot poster readability.
- Completely empty track for 0.00% SAS phase shift (zero visual clutter).
- Multi-layer shadows, gradient headers, recessed tracks, and locked PNG export for Canva.
"""

import os

OUT_DIR = "results/extension/poster_assets/gap_strip_v4"
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Roboto, Arial, sans-serif"

SVG_CODE = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 440" width="1200" height="440">
  <defs>
    <!-- Header Gradients -->
    <linearGradient id="g_hdr_left" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#072D2E"/>
      <stop offset="100%" stop-color="#115E59"/>
    </linearGradient>
    <linearGradient id="g_hdr_right" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0D4F4F"/>
      <stop offset="100%" stop-color="#0D9488"/>
    </linearGradient>

    <!-- Dimensional Bar Gradients -->
    <linearGradient id="g_bar_amber" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#B45309"/>
      <stop offset="55%" stop-color="#D97706"/>
      <stop offset="100%" stop-color="#F59E0B"/>
    </linearGradient>
    <linearGradient id="g_bar_slate" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#64748B"/>
      <stop offset="100%" stop-color="#94A3B8"/>
    </linearGradient>
    <linearGradient id="g_bar_crim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#9F1239"/>
      <stop offset="55%" stop-color="#BE123C"/>
      <stop offset="100%" stop-color="#E11D48"/>
    </linearGradient>

    <!-- Soft Recessed Track -->
    <linearGradient id="g_track" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#DDE5ED"/>
      <stop offset="100%" stop-color="#F1F5F9"/>
    </linearGradient>

    <!-- Footer Pill Tints -->
    <linearGradient id="g_foot_amber" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFBEB"/>
      <stop offset="100%" stop-color="#FEF3C7"/>
    </linearGradient>
    <linearGradient id="g_foot_teal" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#F0FDFA"/>
      <stop offset="100%" stop-color="#CCFBF1"/>
    </linearGradient>
  </defs>

  <!-- =================================================================== -->
  <!-- LEFT CARD: CATALOG GAP (18.81% SAS vs 9.28% EUR)                    -->
  <!-- =================================================================== -->
  <!-- Soft multi-layer elevation shadow -->
  <rect x="14" y="24" width="574" height="404" rx="20" fill="#0B3D3E" opacity="0.04"/>
  <rect x="14" y="20" width="574" height="404" rx="20" fill="#0B3D3E" opacity="0.05"/>
  <rect x="14" y="16" width="574" height="404" rx="20" fill="#0B3D3E" opacity="0.07"/>

  <!-- Card body -->
  <rect x="14" y="10" width="574" height="408" rx="20" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="1.8"/>

  <!-- Flush Gradient Header Band -->
  <path d="M 34 10 H 568 A 20 20 0 0 1 588 30 V 82 H 14 V 30 A 20 20 0 0 1 34 10 Z" fill="url(#g_hdr_left)"/>
  <line x1="14" y1="82" x2="588" y2="82" stroke="#5EEAD4" stroke-width="2" opacity="0.5"/>

  <!-- Header Icon: Magnifying Lens -->
  <circle cx="56" cy="46" r="19" fill="#FFFFFF" opacity="0.14"/>
  <circle cx="53.5" cy="43.5" r="8" fill="none" stroke="#FCD34D" stroke-width="2.8"/>
  <line x1="59.5" y1="49.5" x2="66" y2="56" stroke="#FCD34D" stroke-width="3.0" stroke-linecap="round"/>

  <text x="90" y="56" font-family="{FONT}" font-size="27" font-weight="800" fill="#FFFFFF" letter-spacing="0.6">CATALOG GAP</text>

  <!-- Clean Large Subtitle -->
  <text x="38" y="122" font-family="{FONT}" font-size="22.5" font-weight="700" fill="#475569">Uncalled Gene Evaluations</text>
  <line x1="38" y1="136" x2="564" y2="136" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Bar Row 1: SAS (18.81%) -->
  <rect x="38" y="156" width="76" height="46" rx="11" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1.6"/>
  <text x="76" y="187.5" text-anchor="middle" font-family="{FONT}" font-size="24" font-weight="800" fill="#92400E">SAS</text>

  <!-- Recessed Track -->
  <rect x="128" y="160" width="260" height="38" rx="19" fill="url(#g_track)" stroke="#CBD5E1" stroke-width="1.2"/>
  <!-- Filled Amber Bar (18.81 / 21.0 * 260 = 233 px) + Specular Gloss -->
  <rect x="128" y="160" width="233" height="38" rx="19" fill="url(#g_bar_amber)"/>
  <rect x="136" y="164" width="217" height="10" rx="5" fill="#FFFFFF" opacity="0.25"/>
  <!-- Giant Value -->
  <text x="404" y="194" font-family="{FONT}" font-size="44" font-weight="800" fill="#B45309">18.81%</text>

  <!-- Bar Row 2: EUR (9.28%) -->
  <rect x="38" y="224" width="76" height="46" rx="11" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.6"/>
  <text x="76" y="255.5" text-anchor="middle" font-family="{FONT}" font-size="24" font-weight="800" fill="#475569">EUR</text>

  <rect x="128" y="228" width="260" height="38" rx="19" fill="url(#g_track)" stroke="#CBD5E1" stroke-width="1.2"/>
  <!-- Filled Slate Bar (9.28 / 21.0 * 260 = 115 px) -->
  <rect x="128" y="228" width="115" height="38" rx="19" fill="url(#g_bar_slate)"/>
  <rect x="136" y="232" width="99" height="10" rx="5" fill="#FFFFFF" opacity="0.25"/>
  <text x="404" y="262" font-family="{FONT}" font-size="44" font-weight="800" fill="#475569">9.28%</text>

  <!-- Crisp 1-Line Descriptive Takeaway Bar -->
  <rect x="38" y="302" width="526" height="88" rx="14" fill="#B45309" opacity="0.06" transform="translate(0, 3)"/>
  <rect x="38" y="302" width="526" height="88" rx="14" fill="url(#g_foot_amber)" stroke="#FCD34D" stroke-width="1.6"/>
  <rect x="38" y="302" width="10" height="88" rx="5" fill="#D97706"/>
  <text x="64" y="340" font-family="{FONT}" font-size="23" font-weight="800" fill="#0F172A">2× higher gap in South Asians</text>
  <text x="64" y="372" font-family="{FONT}" font-size="21" font-weight="600" fill="#78350F">Driven by unassigned <tspan font-style="italic">*40</tspan> &amp; <tspan font-style="italic">*54</tspan> alleles</text>


  <!-- =================================================================== -->
  <!-- RIGHT CARD: PHASE LOSS (0.00% EMPTY TRACK vs 1.59% EUR)             -->
  <!-- =================================================================== -->
  <!-- Soft multi-layer elevation shadow -->
  <rect x="612" y="24" width="574" height="404" rx="20" fill="#0B3D3E" opacity="0.04"/>
  <rect x="612" y="20" width="574" height="404" rx="20" fill="#0B3D3E" opacity="0.05"/>
  <rect x="612" y="16" width="574" height="404" rx="20" fill="#0B3D3E" opacity="0.07"/>

  <!-- Card body -->
  <rect x="612" y="10" width="574" height="408" rx="20" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="1.8"/>

  <!-- Flush Gradient Header Band -->
  <path d="M 632 10 H 1166 A 20 20 0 0 1 1186 30 V 82 H 612 V 30 A 20 20 0 0 1 632 10 Z" fill="url(#g_hdr_right)"/>
  <line x1="612" y1="82" x2="1186" y2="82" stroke="#99F6E4" stroke-width="2" opacity="0.6"/>

  <!-- Header Icon: Shield Check -->
  <circle cx="654" cy="46" r="19" fill="#FFFFFF" opacity="0.16"/>
  <path d="M 654 32 L 665 36.5 V 46 C 665 53 660 58 654 60.5 C 648 58 643 53 643 46 V 36.5 Z" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linejoin="round"/>
  <polyline points="649,46 652.5,49.5 659.5,42" fill="none" stroke="#99F6E4" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>

  <text x="688" y="56" font-family="{FONT}" font-size="27" font-weight="800" fill="#FFFFFF" letter-spacing="0.6">PHASE LOSS (| → /)</text>

  <!-- Clean Large Subtitle -->
  <text x="636" y="122" font-family="{FONT}" font-size="22.5" font-weight="700" fill="#475569">Phenotype Shift (Unphased)</text>
  <line x1="636" y1="136" x2="1162" y2="136" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Bar Row 1: SAS (0.00% — COMPLETELY EMPTY TRACK) -->
  <rect x="636" y="156" width="76" height="46" rx="11" fill="#CCFBF1" stroke="#0D9488" stroke-width="1.6"/>
  <text x="674" y="187.5" text-anchor="middle" font-family="{FONT}" font-size="24" font-weight="800" fill="#0B3D3E">SAS</text>

  <!-- 100% Empty Recessed Track (zero bar, zero pill inside) -->
  <rect x="726" y="160" width="260" height="38" rx="19" fill="url(#g_track)" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="1002" y="194" font-family="{FONT}" font-size="44" font-weight="800" fill="#0D9488">0.00%</text>

  <!-- Bar Row 2: EUR (1.59%) -->
  <rect x="636" y="224" width="76" height="46" rx="11" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.6"/>
  <text x="674" y="255.5" text-anchor="middle" font-family="{FONT}" font-size="24" font-weight="800" fill="#475569">EUR</text>

  <rect x="726" y="228" width="260" height="38" rx="19" fill="url(#g_track)" stroke="#CBD5E1" stroke-width="1.2"/>
  <!-- Filled Crimson Bar (1.59 / 2.0 * 260 = 207 px) -->
  <rect x="726" y="228" width="207" height="38" rx="19" fill="url(#g_bar_crim)"/>
  <rect x="734" y="232" width="191" height="10" rx="5" fill="#FFFFFF" opacity="0.25"/>
  <text x="1002" y="262" font-family="{FONT}" font-size="44" font-weight="800" fill="#BE123C">1.59%</text>

  <!-- Crisp 1-Line Descriptive Takeaway Bar -->
  <rect x="636" y="302" width="526" height="88" rx="14" fill="#0B3D3E" opacity="0.06" transform="translate(0, 3)"/>
  <rect x="636" y="302" width="526" height="88" rx="14" fill="url(#g_foot_teal)" stroke="#5EEAD4" stroke-width="1.6"/>
  <rect x="636" y="302" width="10" height="88" rx="5" fill="#0D9488"/>
  <text x="662" y="340" font-family="{FONT}" font-size="23" font-weight="800" fill="#0F172A">CPIC scoring buffers SAS swaps</text>
  <text x="662" y="372" font-family="{FONT}" font-size="21" font-weight="600" fill="#0B3D3E">Supports reliable unphased PCR panels</text>
</svg>
'''

svg_path = os.path.join(OUT_DIR, "poster_sec4_gap_strip_v4.svg")
with open(svg_path, "w", encoding="utf-8") as f:
    f.write(SVG_CODE)

preview_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Gap Analysis Strip (v4 — Large Print Scale)</title>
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
    .bar {{
      width: 100%;
      max-width: 1200px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 14px;
      flex-wrap: wrap;
      gap: 12px;
    }}
    h1 {{ margin: 0 0 4px; font-size: 19px; color: #0B3D3E; }}
    p {{ margin: 0; font-size: 13px; color: #475569; }}
    button {{
      border: none;
      border-radius: 8px;
      padding: 10px 18px;
      font-weight: 700;
      font-size: 13px;
      cursor: pointer;
      background: #0B3D3E;
      color: #FFFFFF;
    }}
    button:hover {{ background: #115E59; }}
    .stage {{
      width: 100%;
      max-width: 1200px;
      background: #FFFFFF;
      border: 1.5px dashed #99D5CE;
      border-radius: 14px;
      padding: 14px;
      box-sizing: border-box;
    }}
    .stage svg {{ width: 100%; height: auto; display: block; }}
    .zoom-test {{
      margin-top: 18px;
      width: 360px;
      background: #FFFFFF;
      border: 1px solid #CBD5E1;
      border-radius: 10px;
      padding: 8px;
      text-align: center;
    }}
    .zoom-test span {{ display: block; font-size: 11px; color: #64748B; margin-bottom: 6px; font-weight: 700; }}
    .zoom-test svg {{ width: 100%; height: auto; display: block; }}
  </style>
</head>
<body>
  <div class="bar">
    <div>
      <h1>Gap Analysis &amp; Phase Strip (v4 — Oversized Poster Scale)</h1>
      <p>Includes a live <strong>Zoomed-Out Preview</strong> below so you can verify readability before uploading the 2400×880 PNG to Canva.</p>
    </div>
    <button onclick="exportPng()">Download Transparent HD PNG (2400×880)</button>
  </div>

  <div class="stage" id="svgWrap">{SVG_CODE}</div>

  <div class="zoom-test">
    <span>ZOOMED-OUT CANVA PREVIEW (~30% SCALE)</span>
    {SVG_CODE}
  </div>

  <script>
    function exportPng() {{
      const svgEl = document.querySelector('#svgWrap svg');
      const xml = new XMLSerializer().serializeToString(svgEl);
      const b64 = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(xml)));
      const img = new Image();
      img.onload = () => {{
        const c = document.createElement('canvas');
        c.width = 2400;
        c.height = 880;
        const ctx = c.getContext('2d');
        ctx.drawImage(img, 0, 0, c.width, c.height);
        const a = document.createElement('a');
        a.download = 'poster_sec4_gap_strip_v4_transparent.png';
        a.href = c.toDataURL('image/png');
        a.click();
      }};
      img.src = b64;
    }}
  </script>
</body>
</html>
'''

html_path = os.path.join(OUT_DIR, "preview_and_export.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(preview_html)

print(f"[SUCCESS] Saved v4 SVG -> {svg_path}")
print(f"[SUCCESS] Saved v4 Preview & Exporter -> {html_path}")
