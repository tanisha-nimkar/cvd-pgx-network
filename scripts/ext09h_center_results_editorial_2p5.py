#!/usr/bin/env python3
"""
scripts/ext09h_center_results_editorial_2p5.py
Compact 2.5-block Center Column Results infographic (1000x1060 SVG -> 2000x2120 HD PNG):
  Tier 1 (462 px): Exponential Dose Surge (0.46% -> 4.87%, 10.5x) + 5-Cohort Medallion Fingerprint
  Tier 2 (264 px): 5-Probe vs 4-Probe Assay Chip Compression (-0.07 pp, LOCO J = 0.87)
  Tier 3 (274 px): Proportional Curved Sankey Mask Sieve (34 -> 30 accessible | 4 kept ./.)
Minimal text, poster-scale typography (22-52 px), and 1-click full or per-tier PNG export.
"""

import os

OUT_DIR = "results/extension/poster_assets/center_results_editorial"
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Roboto, Arial, sans-serif"

# -------------------------------------------------------------------------
# TIER 1 (1000 x 462): DOSE SURGE + 5-COHORT MEDALLION FINGERPRINT
# -------------------------------------------------------------------------
COHORTS = [
    ("ITU", "Telugu",   "7.87%", "#881337", "#FFFFFF", "#881337", False),
    ("BEB", "Bengali",  "6.58%", "#AD163E", "#FFFFFF", "#AD163E", False),
    ("STU", "Tamil",    "5.49%", "#CE1A45", "#FFFFFF", "#CE1A45", False),
    ("PJL", "Punjabi",  "4.49%", "#E5345B", "#FFFFFF", "#E5345B", False),
    ("GIH", "Gujarati", "0.00%", "#FFFFFF", "#475569", "#94A3B8", True),
]

medallions = []
xs = [132, 316, 500, 684, 868]
for cx, (code, name, pct, bg, fg, ec, is_zero) in zip(xs, COHORTS):
    dash = ' stroke-dasharray="7 5"' if is_zero else ""
    gloss = "" if is_zero else f'<ellipse cx="{cx}" cy="354" rx="30" ry="11" fill="#FFFFFF" opacity="0.18"/>'
    shadow = "" if is_zero else f'<circle cx="{cx}" cy="387" r="52" fill="#881337" opacity="0.13"/>'
    medallions.append(f'''
  {shadow}
  <circle cx="{cx}" cy="382" r="52" fill="{bg}" stroke="{ec}" stroke-width="2.6"{dash}/>
  {gloss}
  <text x="{cx}" y="370" text-anchor="middle" font-family="{FONT}" font-size="21" font-weight="800" fill="{fg}" letter-spacing="0.5">{code}</text>
  <text x="{cx}" y="405" text-anchor="middle" font-family="{FONT}" font-size="27" font-weight="800" fill="{fg}">{pct}</text>
  <text x="{cx}" y="454" text-anchor="middle" font-family="{FONT}" font-size="18.5" font-weight="700" fill="#334155">{name}</text>
''')

SVG_TIER1 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 472" width="1000" height="472">
  <defs>
    <linearGradient id="t1_hdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#072D2E"/><stop offset="100%" stop-color="#115E59"/>
    </linearGradient>
    <linearGradient id="t1_curve" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0%" stop-color="#64748B"/>
      <stop offset="38%" stop-color="#E11D48"/>
      <stop offset="100%" stop-color="#881337"/>
    </linearGradient>
    <linearGradient id="t1_area" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#E11D48" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#E11D48" stop-opacity="0.01"/>
    </linearGradient>
    <linearGradient id="t1_badge" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFF5F6"/><stop offset="100%" stop-color="#FFE4E6"/>
    </linearGradient>
  </defs>

  <!-- Soft Elevation Shadow -->
  <rect x="12" y="18" width="976" height="446" rx="22" fill="#0B3D3E" opacity="0.05"/>
  <rect x="12" y="13" width="976" height="446" rx="22" fill="#0B3D3E" opacity="0.06"/>
  <rect x="12" y="8" width="976" height="452" rx="22" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="2"/>

  <!-- Header -->
  <path d="M 34 8 H 966 A 22 22 0 0 1 988 30 V 62 H 12 V 30 A 22 22 0 0 1 34 8 Z" fill="url(#t1_hdr)"/>
  <line x1="12" y1="62" x2="988" y2="62" stroke="#5EEAD4" stroke-width="2" opacity="0.5"/>
  <text x="38" y="44" font-family="{FONT}" font-size="24" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">1. DOSE ESCALATION JUMP &amp; COHORT FINGERPRINT</text>
  <text x="962" y="43" text-anchor="end" font-family="{FONT}" font-size="17" font-weight="700" fill="#99F6E4">Atorvastatin + Clopidogrel (SAS)</text>

  <!-- Subtle Horizontal Baseline -->
  <line x1="210" y1="252" x2="770" y2="252" stroke="#CBD5E1" stroke-width="1.8"/>

  <!-- Shaded Exponential Surge Area -->
  <path d="M 240 252 L 240 238 C 475 238, 560 112, 748 112 L 748 252 Z" fill="url(#t1_area)"/>
  <!-- Thick Sweeping Surge Curve -->
  <path d="M 240 238 C 475 238, 560 112, 748 112" fill="none" stroke="url(#t1_curve)" stroke-width="9" stroke-linecap="round"/>

  <!-- Left Anchor: 40 mg (0.46%) -->
  <circle cx="240" cy="238" r="14" fill="#64748B" stroke="#FFFFFF" stroke-width="4"/>
  <text x="208" y="236" text-anchor="end" font-family="{FONT}" font-size="44" font-weight="800" fill="#475569">0.46%</text>
  <rect x="86" y="246" width="120" height="32" rx="16" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="146" y="268" text-anchor="middle" font-family="{FONT}" font-size="18.5" font-weight="800" fill="#334155">40 mg</text>

  <!-- Right Anchor: 80 mg (4.87%) -->
  <circle cx="748" cy="112" r="24" fill="#BE123C" opacity="0.18"/>
  <circle cx="748" cy="112" r="15" fill="#BE123C" stroke="#FFFFFF" stroke-width="4"/>
  <text x="782" y="122" text-anchor="start" font-family="{FONT}" font-size="48" font-weight="800" fill="#BE123C">4.87%</text>
  <rect x="782" y="136" width="124" height="34" rx="17" fill="#FFF1F2" stroke="#FDA4AF" stroke-width="1.8"/>
  <text x="844" y="159" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="800" fill="#BE123C">80 mg</text>

  <!-- Giant Floating 10.5x Emblem -->
  <rect x="330" y="82" width="248" height="92" rx="18" fill="#BE123C" opacity="0.06" transform="translate(0, 4)"/>
  <rect x="330" y="82" width="248" height="92" rx="18" fill="url(#t1_badge)" stroke="#FDA4AF" stroke-width="2"/>
  <text x="454" y="136" text-anchor="middle" font-family="{FONT}" font-size="52" font-weight="800" fill="#BE123C">10.5×</text>
  <text x="454" y="162" text-anchor="middle" font-family="{FONT}" font-size="17.5" font-weight="700" fill="#881337"><tspan font-style="italic">p</tspan> = 5.38 × 10⁻⁵</text>

  <!-- Connecting Branch From 80 mg Down to 5-Cohort Fingerprint -->
  <line x1="748" y1="136" x2="748" y2="294" stroke="#FDA4AF" stroke-width="2.4" stroke-dasharray="5 4"/>
  <line x1="44" y1="296" x2="956" y2="296" stroke="#E2E8F0" stroke-width="1.8"/>
  <rect x="242" y="280" width="516" height="32" rx="16" fill="#0B3D3E"/>
  <text x="500" y="302" text-anchor="middle" font-family="{FONT}" font-size="17.5" font-weight="800" fill="#FFFFFF">80 mg Reference-Cohort Fingerprint · ITU vs. GIH (<tspan font-style="italic">p</tspan> = 0.0139)</text>

  <!-- 5 Uniform Cohort Medallions -->
  {"".join(medallions)}
</svg>
'''

# -------------------------------------------------------------------------
# TIER 2 (1000 x 268): 5-PROBE vs 4-PROBE ASSAY CHIP COMPRESSION
# -------------------------------------------------------------------------
probes_left = []
for px in [86, 149, 212, 275, 338]:
    probes_left.append(f'''
  <circle cx="{px}" cy="134" r="18" fill="#64748B" stroke="#CBD5E1" stroke-width="2.2"/>
  <circle cx="{px}" cy="134" r="8" fill="#E2E8F0"/>
''')

probes_right = []
for idx, px in enumerate([662, 725, 788, 851, 914]):
    if idx < 4:
        probes_right.append(f'''
  <circle cx="{px}" cy="134" r="21" fill="#14B8A6" opacity="0.18"/>
  <circle cx="{px}" cy="134" r="18" fill="url(#t2_teal)" stroke="#0B3D3E" stroke-width="2"/>
  <circle cx="{px}" cy="134" r="7" fill="#CCFBF1"/>
''')
    else:
        probes_right.append(f'''
  <circle cx="{px}" cy="134" r="18" fill="#FFFFFF" stroke="#94A3B8" stroke-width="2.4" stroke-dasharray="5 4"/>
  <text x="{px}" y="140" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="800" fill="#94A3B8">−</text>
''')

SVG_TIER2 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 268" width="1000" height="268">
  <defs>
    <linearGradient id="t2_hdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0D4F4F"/><stop offset="100%" stop-color="#0D9488"/>
    </linearGradient>
    <linearGradient id="t2_teal" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#14B8A6"/><stop offset="100%" stop-color="#0F766E"/>
    </linearGradient>
    <marker id="t2_arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0D9488"/>
    </marker>
  </defs>

  <!-- Soft Shadow + Card -->
  <rect x="12" y="18" width="976" height="242" rx="22" fill="#0B3D3E" opacity="0.05"/>
  <rect x="12" y="13" width="976" height="242" rx="22" fill="#0B3D3E" opacity="0.06"/>
  <rect x="12" y="8" width="976" height="248" rx="22" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="2"/>

  <!-- Header -->
  <path d="M 34 8 H 966 A 22 22 0 0 1 988 30 V 60 H 12 V 30 A 22 22 0 0 1 34 8 Z" fill="url(#t2_hdr)"/>
  <line x1="12" y1="60" x2="988" y2="60" stroke="#99F6E4" stroke-width="2" opacity="0.5"/>
  <text x="38" y="42" font-family="{FONT}" font-size="24" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">2. PANEL COMPRESSION TRADE-OFF</text>
  <text x="962" y="41" text-anchor="end" font-family="{FONT}" font-size="17" font-weight="700" fill="#CCFBF1">SAS Actionability Concordance</text>

  <!-- LEFT CHIP: 5-Marker Comparator -->
  <rect x="38" y="76" width="348" height="162" rx="18" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2"/>
  <text x="212" y="104" text-anchor="middle" font-family="{FONT}" font-size="18.5" font-weight="800" fill="#475569" letter-spacing="0.5">5-MARKER COMPARATOR</text>
  {"".join(probes_left)}
  <text x="212" y="218" text-anchor="middle" font-family="{FONT}" font-size="46" font-weight="800" fill="#475569">80.98%</text>

  <!-- CENTER BRIDGE: -0.07 pp + LOCO -->
  <line x1="396" y1="134" x2="600" y2="134" stroke="#0D9488" stroke-width="4" marker-end="url(#t2_arr)"/>
  <rect x="414" y="96" width="168" height="76" rx="16" fill="#0B3D3E"/>
  <text x="498" y="136" text-anchor="middle" font-family="{FONT}" font-size="31" font-weight="800" fill="#FFFFFF">−0.07 pp</text>
  <text x="498" y="160" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="700" fill="#99F6E4">−1 Marker</text>

  <rect x="408" y="192" width="184" height="36" rx="18" fill="#F0FDFA" stroke="#0D9488" stroke-width="1.6"/>
  <text x="500" y="216" text-anchor="middle" font-family="{FONT}" font-size="17.5" font-weight="800" fill="#0B3D3E">LOCO · J = 0.87</text>

  <!-- RIGHT CHIP: 4-Marker Panel (Ours) -->
  <rect x="614" y="76" width="348" height="162" rx="18" fill="#F0FDFA" stroke="#0D9488" stroke-width="2.2"/>
  <text x="788" y="104" text-anchor="middle" font-family="{FONT}" font-size="18.5" font-weight="800" fill="#0B3D3E" letter-spacing="0.5">4-MARKER PANEL (OURS)</text>
  {"".join(probes_right)}
  <text x="788" y="218" text-anchor="middle" font-family="{FONT}" font-size="46" font-weight="800" fill="#0B3D3E">80.91%</text>
</svg>
'''

# -------------------------------------------------------------------------
# TIER 3 (1000 x 278): PROPORTIONAL CURVED SANKEY MASK SIEVE
# -------------------------------------------------------------------------
SVG_TIER3 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 278" width="1000" height="278">
  <defs>
    <linearGradient id="t3_hdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#072D2E"/><stop offset="100%" stop-color="#115E59"/>
    </linearGradient>
    <linearGradient id="t3_flow_teal" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0D9488" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#5EEAD4" stop-opacity="0.45"/>
    </linearGradient>
    <linearGradient id="t3_flow_crim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#BE123C" stop-opacity="0.88"/>
      <stop offset="100%" stop-color="#FDA4AF" stop-opacity="0.55"/>
    </linearGradient>
    <linearGradient id="t3_teal_btn" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#14B8A6"/><stop offset="100%" stop-color="#0F766E"/>
    </linearGradient>
    <linearGradient id="t3_crim_btn" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#E11D48"/><stop offset="100%" stop-color="#9F1239"/>
    </linearGradient>
  </defs>

  <!-- Soft Shadow + Card -->
  <rect x="12" y="18" width="976" height="252" rx="22" fill="#0B3D3E" opacity="0.05"/>
  <rect x="12" y="13" width="976" height="252" rx="22" fill="#0B3D3E" opacity="0.06"/>
  <rect x="12" y="8" width="976" height="258" rx="22" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="2"/>

  <!-- Header -->
  <path d="M 34 8 H 966 A 22 22 0 0 1 988 30 V 60 H 12 V 30 A 22 22 0 0 1 34 8 Z" fill="url(#t3_hdr)"/>
  <line x1="12" y1="60" x2="988" y2="60" stroke="#5EEAD4" stroke-width="2" opacity="0.5"/>
  <text x="38" y="42" font-family="{FONT}" font-size="24" font-weight="800" fill="#FFFFFF" letter-spacing="0.5">3. GRCh38 ACCESSIBILITY-MASK AUDIT</text>
  <text x="962" y="41" text-anchor="end" font-family="{FONT}" font-size="17" font-weight="700" fill="#99F6E4">PharmCAT Core QC Gate</text>

  <!-- Input Trunk (34 -> Mask Gate) -->
  <rect x="210" y="122" width="94" height="82" fill="#CBD5E1" opacity="0.55"/>

  <!-- Left Node: 34 Missing Core Sites -->
  <rect x="38" y="100" width="178" height="126" rx="18" fill="#F1F5F9" stroke="#64748B" stroke-width="2"/>
  <text x="127" y="164" text-anchor="middle" font-family="{FONT}" font-size="54" font-weight="800" fill="#0F172A">34</text>
  <text x="127" y="198" text-anchor="middle" font-family="{FONT}" font-size="18.5" font-weight="800" fill="#475569">Missing Sites</text>

  <!-- Proportional Sankey Ribbons (30 thick teal vs 4 thin crimson) -->
  <path d="M 346 122 C 434 122, 434 82, 520 82 L 520 150 C 434 150, 434 190, 346 190 Z" fill="url(#t3_flow_teal)"/>
  <path d="M 346 192 C 434 192, 434 212, 520 212 L 520 228 C 434 228, 434 208, 346 208 Z" fill="url(#t3_flow_crim)"/>

  <!-- Vertical Optical Mask Filter Gate -->
  <rect x="302" y="76" width="48" height="174" rx="24" fill="#0B3D3E" stroke="#5EEAD4" stroke-width="2.4"/>
  <text x="326" y="163" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="800" fill="#FFFFFF" letter-spacing="1.6" transform="rotate(-90 326 163)">STRICT MASK</text>

  <!-- Top Outcome: 30 Accessible (0|0) -->
  <rect x="520" y="76" width="442" height="100" rx="16" fill="#F0FDFA" stroke="#0D9488" stroke-width="2.2"/>
  <rect x="532" y="88" width="84" height="76" rx="12" fill="url(#t3_teal_btn)"/>
  <text x="574" y="143" text-anchor="middle" font-family="{FONT}" font-size="46" font-weight="800" fill="#FFFFFF">30</text>
  <text x="634" y="118" font-family="{FONT}" font-size="24" font-weight="800" fill="#0B3D3E">Accessible → 0|0</text>
  <text x="634" y="152" font-family="{FONT}" font-size="22.5" font-weight="800" fill="#0F766E"><tspan font-style="italic">SLCO1B1</tspan>: 32.9% → 98.2%</text>

  <!-- Bottom Outcome: 4 Inaccessible (./.) -->
  <rect x="520" y="186" width="442" height="66" rx="16" fill="#FFF5F6" stroke="#BE123C" stroke-width="2.2"/>
  <rect x="532" y="194" width="84" height="50" rx="12" fill="url(#t3_crim_btn)"/>
  <text x="574" y="232" text-anchor="middle" font-family="{FONT}" font-size="38" font-weight="800" fill="#FFFFFF">4</text>
  <text x="634" y="227" font-family="{FONT}" font-size="23.5" font-weight="800" fill="#9F1239">Inaccessible → Kept ./.</text>
</svg>
'''

for name, content in [
    ("tier1_dose_cohort.svg", SVG_TIER1),
    ("tier2_chip_compression.svg", SVG_TIER2),
    ("tier3_sankey_mask.svg", SVG_TIER3),
]:
    with open(os.path.join(OUT_DIR, name), "w", encoding="utf-8") as f:
        f.write(content)

PREVIEW_HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Center Column — Compact 2.5-Block Editorial Results</title>
  <style>
    body {{ font-family: {FONT}; background: #E6F4F1; color: #0F172A; margin: 0; padding: 24px; display: flex; flex-direction: column; align-items: center; }}
    .bar {{ width: 100%; max-width: 1180px; display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; flex-wrap: wrap; gap: 12px; }}
    h1 {{ margin: 0 0 4px; font-size: 19px; color: #0B3D3E; }}
    p {{ margin: 0; font-size: 13px; color: #475569; }}
    .btns {{ display: flex; gap: 8px; flex-wrap: wrap; }}
    button {{ border: none; border-radius: 8px; padding: 9px 14px; font-weight: 700; font-size: 12.5px; cursor: pointer; }}
    .b-main {{ background: #BE123C; color: #fff; }}
    .b-main:hover {{ background: #9F1239; }}
    .b-sub {{ background: #0B3D3E; color: #fff; }}
    .b-sub:hover {{ background: #115E59; }}
    .grid {{ display: grid; grid-template-columns: 1fr 310px; gap: 22px; width: 100%; max-width: 1180px; align-items: start; }}
    .stack {{ display: flex; flex-direction: column; gap: 10px; background: #fff; padding: 14px; border-radius: 16px; border: 1.5px dashed #99D5CE; }}
    .stack svg {{ width: 100%; height: auto; display: block; }}
    .zoom {{ background: #fff; border: 1.5px solid #B8DBD7; border-radius: 14px; padding: 12px; position: sticky; top: 18px; }}
    .zoom h3 {{ margin: 0 0 8px; font-size: 11.5px; text-align: center; color: #0B3D3E; letter-spacing: 0.5px; }}
    .zoom svg {{ width: 100%; height: auto; display: block; margin-bottom: 5px; }}
  </style>
</head>
<body>
  <div class="bar">
    <div>
      <h1>Center Column — Compact 2.5-Block Editorial Results</h1>
      <p>Download the single <strong>2000×2100 Combined Stack PNG</strong> for instant placement, or export individual tiers to tweak spacing in Canva.</p>
    </div>
    <div class="btns">
      <button class="b-main" onclick="exportAll()">Download Combined 2.5-Block PNG</button>
      <button class="b-sub" onclick="exportTier('t1', 2000, 944, 'center_tier1_dose_cohort.png')">Tier 1 PNG</button>
      <button class="b-sub" onclick="exportTier('t2', 2000, 536, 'center_tier2_chip_compression.png')">Tier 2 PNG</button>
      <button class="b-sub" onclick="exportTier('t3', 2000, 556, 'center_tier3_sankey_mask.png')">Tier 3 PNG</button>
    </div>
  </div>

  <div class="grid">
    <div class="stack">
      <div id="t1">{SVG_TIER1}</div>
      <div id="t2">{SVG_TIER2}</div>
      <div id="t3">{SVG_TIER3}</div>
    </div>
    <div class="zoom">
      <h3>ZOOMED-OUT CANVA PREVIEW (~30%)</h3>
      {SVG_TIER1}
      {SVG_TIER2}
      {SVG_TIER3}
    </div>
  </div>

  <script>
    function loadSvg(id, cb) {{
      const xml = new XMLSerializer().serializeToString(document.querySelector('#' + id + ' svg'));
      const img = new Image();
      img.onload = () => cb(img);
      img.src = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(xml)));
    }}
    function exportTier(id, w, h, fname) {{
      loadSvg(id, (img) => {{
        const c = document.createElement('canvas');
        c.width = w; c.height = h;
        c.getContext('2d').drawImage(img, 0, 0, w, h);
        const a = document.createElement('a');
        a.download = fname;
        a.href = c.toDataURL('image/png');
        a.click();
      }});
    }}
    function exportAll() {{
      loadSvg('t1', (i1) => {{
        loadSvg('t2', (i2) => {{
          loadSvg('t3', (i3) => {{
            const c = document.createElement('canvas');
            c.width = 2000; c.height = 2096;
            const ctx = c.getContext('2d');
            ctx.drawImage(i1, 0, 0, 2000, 944);
            ctx.drawImage(i2, 0, 974, 2000, 536);
            ctx.drawImage(i3, 0, 1540, 2000, 556);
            const a = document.createElement('a');
            a.download = 'poster_center_results_2p5_editorial.png';
            a.href = c.toDataURL('image/png');
            a.click();
          }});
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

print(f"[SUCCESS] 2.5-Block Editorial Results ready -> {html_path}")
