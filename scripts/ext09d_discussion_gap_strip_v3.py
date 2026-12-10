#!/usr/bin/env python3
"""
scripts/ext09d_discussion_gap_strip_v3.py
Generates a publication-grade, graphically polished Gap Analysis & Impact Strip
(exact 1200x400 vector geometry -> 2400x800 300-DPI PNG via browser export)
with layered drop shadows, header gradients, micro-icons, glossy progress bars,
and guaranteed non-overlapping typography.
"""

import os

OUT_DIR = "results/extension/poster_assets/gap_strip_v3"
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Roboto, Arial, sans-serif"

SVG_CODE = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" width="1200" height="400">
  <defs>
    <!-- Header Gradients -->
    <linearGradient id="g_hdr_left" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#083233"/>
      <stop offset="100%" stop-color="#115E59"/>
    </linearGradient>
    <linearGradient id="g_hdr_right" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F5252"/>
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
      <stop offset="60%" stop-color="#BE123C"/>
      <stop offset="100%" stop-color="#E11D48"/>
    </linearGradient>

    <!-- Soft Callout Surface Gradients -->
    <linearGradient id="g_box_amber" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFBEB"/>
      <stop offset="100%" stop-color="#FEF3C7"/>
    </linearGradient>
    <linearGradient id="g_box_teal" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#F0FDFA"/>
      <stop offset="100%" stop-color="#CCFBF1"/>
    </linearGradient>

    <!-- Track Inner Depth -->
    <linearGradient id="g_track" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#DCE4EC"/>
      <stop offset="100%" stop-color="#EEF2F6"/>
    </linearGradient>
  </defs>

  <!-- =================================================================== -->
  <!-- LEFT CARD: SOUTH ASIAN CATALOG GAP                                  -->
  <!-- =================================================================== -->
  <!-- Multi-layered soft elevation shadow -->
  <rect x="18" y="23" width="570" height="366" rx="18" fill="#0B3D3E" opacity="0.04"/>
  <rect x="18" y="19" width="570" height="366" rx="18" fill="#0B3D3E" opacity="0.05"/>
  <rect x="18" y="16" width="570" height="366" rx="18" fill="#0B3D3E" opacity="0.06"/>

  <!-- Card surface -->
  <rect x="18" y="12" width="570" height="368" rx="18" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="1.6"/>

  <!-- Top gradient header band (flush rounded top) -->
  <path d="M 36 12 H 570 A 18 18 0 0 1 588 30 V 68 H 18 V 30 A 18 18 0 0 1 36 12 Z" fill="url(#g_hdr_left)"/>
  <!-- Subtle header bottom highlight -->
  <line x1="18" y1="68" x2="588" y2="68" stroke="#5EEAD4" stroke-width="1.5" opacity="0.5"/>

  <!-- Vector Micro-Icon: Magnifying Glass + Gap Pulse -->
  <circle cx="52" cy="40" r="15" fill="#FFFFFF" opacity="0.14"/>
  <circle cx="50" cy="38" r="6.5" fill="none" stroke="#FCD34D" stroke-width="2.2"/>
  <line x1="55" y1="43" x2="60.5" y2="48.5" stroke="#FCD34D" stroke-width="2.4" stroke-linecap="round"/>

  <!-- Header Title -->
  <text x="78" y="46" font-family="{FONT}" font-size="17" font-weight="800" fill="#FFFFFF" letter-spacing="0.8">SOUTH ASIAN CATALOG GAP</text>

  <!-- Section Subtitle -->
  <text x="42" y="99" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#475569">Uncalled Rate Across Evaluated Gene Calls</text>
  <line x1="42" y1="110" x2="564" y2="110" stroke="#E2E8F0" stroke-width="1.2"/>

  <!-- Bar Row 1: SAS (18.81%) -->
  <rect x="42" y="127" width="60" height="32" rx="8" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1.2"/>
  <text x="72" y="148.5" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="800" fill="#92400E">SAS</text>

  <!-- Track + subtle vertical guide ticks (no extra numbers) -->
  <rect x="116" y="129" width="322" height="28" rx="14" fill="url(#g_track)" stroke="#CBD5E1" stroke-width="1"/>
  <line x1="223" y1="131" x2="223" y2="155" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="2 2"/>
  <line x1="330" y1="131" x2="330" y2="155" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="2 2"/>

  <!-- Filled Amber Bar (18.81 / 22.0 * 322 = 275px) + Glossy Highlight -->
  <rect x="116" y="129" width="275" height="28" rx="14" fill="url(#g_bar_amber)"/>
  <rect x="122" y="132" width="263" height="8" rx="4" fill="#FFFFFF" opacity="0.24"/>
  <!-- Value Label (plenty of clear room: 452..545 inside 588) -->
  <text x="452" y="151" font-family="{FONT}" font-size="24" font-weight="800" fill="#B45309">18.81%</text>

  <!-- Bar Row 2: EUR (9.28%) -->
  <rect x="42" y="175" width="60" height="32" rx="8" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="72" y="196.5" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="800" fill="#475569">EUR</text>

  <rect x="116" y="177" width="322" height="28" rx="14" fill="url(#g_track)" stroke="#CBD5E1" stroke-width="1"/>
  <line x1="223" y1="179" x2="223" y2="203" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="2 2"/>
  <line x1="330" y1="179" x2="330" y2="203" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="2 2"/>

  <!-- Filled Slate Bar (9.28 / 22.0 * 322 = 136px) -->
  <rect x="116" y="177" width="136" height="28" rx="14" fill="url(#g_bar_slate)"/>
  <rect x="122" y="180" width="124" height="8" rx="4" fill="#FFFFFF" opacity="0.24"/>
  <text x="452" y="199" font-family="{FONT}" font-size="23" font-weight="800" fill="#475569">9.28%</text>

  <!-- Takeaway Callout Box -->
  <rect x="42" y="229" width="522" height="128" rx="14" fill="#B45309" opacity="0.06" transform="translate(0, 3)"/>
  <rect x="42" y="229" width="522" height="128" rx="14" fill="url(#g_box_amber)" stroke="#FCD34D" stroke-width="1.4"/>
  <!-- Thick Left Accent Bar -->
  <rect x="42" y="229" width="8" height="128" rx="4" fill="#D97706"/>

  <text x="66" y="255" font-family="{FONT}" font-size="11.5" font-weight="800" fill="#B45309" letter-spacing="0.9">KEY INTERPRETATION</text>
  <text x="66" y="284" font-family="{FONT}" font-size="15.5" font-weight="700" fill="#0F172A">2× higher uncalled rate in South Asians, driven</text>
  <text x="66" y="309" font-family="{FONT}" font-size="15.5" font-weight="600" fill="#334155">by alleles lacking assigned CPIC function</text>
  <text x="66" y="334" font-family="{FONT}" font-size="15.5" font-weight="700" fill="#78350F">(e.g., <tspan font-style="italic">CYP2C19</tspan> *40 and <tspan font-style="italic">SLCO1B1</tspan> *54).</text>


  <!-- =================================================================== -->
  <!-- RIGHT CARD: PHASE RESILIENCE & ASSAY IMPACT                         -->
  <!-- =================================================================== -->
  <!-- Multi-layered soft elevation shadow -->
  <rect x="612" y="23" width="570" height="366" rx="18" fill="#0B3D3E" opacity="0.04"/>
  <rect x="612" y="19" width="570" height="366" rx="18" fill="#0B3D3E" opacity="0.05"/>
  <rect x="612" y="16" width="570" height="366" rx="18" fill="#0B3D3E" opacity="0.06"/>

  <!-- Card surface -->
  <rect x="612" y="12" width="570" height="368" rx="18" fill="#FFFFFF" stroke="#B8DBD7" stroke-width="1.6"/>

  <!-- Top gradient header band -->
  <path d="M 630 12 H 1164 A 18 18 0 0 1 1182 30 V 68 H 612 V 30 A 18 18 0 0 1 630 12 Z" fill="url(#g_hdr_right)"/>
  <line x1="612" y1="68" x2="1182" y2="68" stroke="#99F6E4" stroke-width="1.5" opacity="0.6"/>

  <!-- Vector Micro-Icon: Shield with Checkmark (Phase Resilience) -->
  <circle cx="646" cy="40" r="15" fill="#FFFFFF" opacity="0.16"/>
  <path d="M 646 29 L 655 32.5 V 40 C 655 45.5 651 49.5 646 51.5 C 641 49.5 637 45.5 637 40 V 32.5 Z" fill="none" stroke="#FFFFFF" stroke-width="2.0" stroke-linejoin="round"/>
  <polyline points="642.2,40.2 645.0,43.0 650.2,37.2" fill="none" stroke="#99F6E4" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Header Title -->
  <text x="672" y="46" font-family="{FONT}" font-size="17" font-weight="800" fill="#FFFFFF" letter-spacing="0.8">PHASE RESILIENCE &amp; ASSAY IMPACT</text>

  <!-- Section Subtitle -->
  <text x="636" y="99" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#475569">Phenotype Shift After Removing Haplotype Phase (| → /)</text>
  <line x1="636" y1="110" x2="1158" y2="110" stroke="#E2E8F0" stroke-width="1.2"/>

  <!-- Bar Row 1: SAS (0.00% — Fully Buffered Pill) -->
  <rect x="636" y="127" width="60" height="32" rx="8" fill="#CCFBF1" stroke="#0D9488" stroke-width="1.2"/>
  <text x="666" y="148.5" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="800" fill="#0B3D3E">SAS</text>

  <rect x="710" y="129" width="322" height="28" rx="14" fill="url(#g_track)" stroke="#CBD5E1" stroke-width="1"/>
  <!-- Crisp intentional Zero-Shift Pill inside Track -->
  <rect x="713" y="132" width="168" height="22" rx="11" fill="#F0FDFA" stroke="#0D9488" stroke-width="1.3"/>
  <polyline points="724,143.2 727.5,146.5 734,139.5" fill="none" stroke="#0D9488" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="742" y="147.2" font-family="{FONT}" font-size="12.5" font-weight="800" fill="#0F766E">Zero Phenotype Shift</text>
  <text x="1046" y="151" font-family="{FONT}" font-size="24" font-weight="800" fill="#0D9488">0.00%</text>

  <!-- Bar Row 2: EUR (1.59%) -->
  <rect x="636" y="175" width="60" height="32" rx="8" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="666" y="196.5" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="800" fill="#475569">EUR</text>

  <rect x="710" y="177" width="322" height="28" rx="14" fill="url(#g_track)" stroke="#CBD5E1" stroke-width="1"/>
  <line x1="817" y1="179" x2="817" y2="203" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="2 2"/>
  <line x1="924" y1="179" x2="924" y2="203" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="2 2"/>

  <!-- Filled Crimson Bar (1.59 / 2.2 * 322 = 233px) -->
  <rect x="710" y="177" width="233" height="28" rx="14" fill="url(#g_bar_crim)"/>
  <rect x="716" y="180" width="221" height="8" rx="4" fill="#FFFFFF" opacity="0.24"/>
  <text x="1046" y="199" font-family="{FONT}" font-size="23" font-weight="800" fill="#BE123C">1.59%</text>

  <!-- Takeaway Callout Box -->
  <rect x="636" y="229" width="522" height="128" rx="14" fill="#0B3D3E" opacity="0.06" transform="translate(0, 3)"/>
  <rect x="636" y="229" width="522" height="128" rx="14" fill="url(#g_box_teal)" stroke="#5EEAD4" stroke-width="1.4"/>
  <!-- Thick Left Accent Bar -->
  <rect x="636" y="229" width="8" height="128" rx="4" fill="#0D9488"/>

  <text x="660" y="255" font-family="{FONT}" font-size="11.5" font-weight="800" fill="#0F766E" letter-spacing="0.9">TRANSLATIONAL SIGNIFICANCE</text>
  <text x="660" y="284" font-family="{FONT}" font-size="15.5" font-weight="700" fill="#0F172A">CPIC activity scoring buffers strand swaps</text>
  <text x="660" y="309" font-family="{FONT}" font-size="15.5" font-weight="600" fill="#334155">(*5/*37 ↔ *1/*15), preserving phenotype calls</text>
  <text x="660" y="334" font-family="{FONT}" font-size="15.5" font-weight="700" fill="#0B3D3E">for reliable, low-cost unphased targeted panels.</text>
</svg>
'''

svg_path = os.path.join(OUT_DIR, "poster_sec4_gap_strip_v3.svg")
with open(svg_path, "w", encoding="utf-8") as f:
    f.write(SVG_CODE)

preview_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Gap Analysis &amp; Impact Strip (v3) — HD Export</title>
  <style>
    body {{
      font-family: {FONT};
      background: #E6F4F1;
      color: #0F172A;
      margin: 0;
      padding: 28px;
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
      margin-bottom: 16px;
      flex-wrap: wrap;
      gap: 12px;
    }}
    h1 {{ margin: 0 0 4px; font-size: 20px; color: #0B3D3E; }}
    p {{ margin: 0; font-size: 13px; color: #475569; }}
    .btns {{ display: flex; gap: 10px; }}
    button {{
      border: none;
      border-radius: 8px;
      padding: 10px 16px;
      font-weight: 700;
      font-size: 13px;
      cursor: pointer;
    }}
    .btn-primary {{ background: #0B3D3E; color: #FFFFFF; }}
    .btn-primary:hover {{ background: #115E59; }}
    .btn-alt {{ background: #FFFFFF; color: #0B3D3E; border: 1.5px solid #0B3D3E; }}
    .btn-alt:hover {{ background: #F0FDFA; }}
    .stage {{
      width: 100%;
      max-width: 1200px;
      background: #FFFFFF;
      border: 1.5px dashed #99D5CE;
      border-radius: 14px;
      padding: 16px;
      box-sizing: border-box;
    }}
    .stage svg {{ width: 100%; height: auto; display: block; }}
  </style>
</head>
<body>
  <div class="bar">
    <div>
      <h1>Discussion Gap Analysis &amp; Impact Strip (v3 — Locked Typography)</h1>
      <p>Export as <strong>300-DPI Transparent PNG (2400×800)</strong> and upload the PNG to Canva so Canva can never overwrite the font.</p>
    </div>
    <div class="btns">
      <button class="btn-primary" onclick="exportPng(false)">Download Transparent HD PNG (2400×800)</button>
      <button class="btn-alt" onclick="exportPng(true)">Download White-BG HD PNG</button>
    </div>
  </div>
  <div class="stage" id="svgWrap">{SVG_CODE}</div>

  <script>
    function exportPng(whiteBg) {{
      const svgEl = document.querySelector('#svgWrap svg');
      const xml = new XMLSerializer().serializeToString(svgEl);
      const b64 = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(xml)));
      const img = new Image();
      img.onload = () => {{
        const c = document.createElement('canvas');
        c.width = 2400;
        c.height = 800;
        const ctx = c.getContext('2d');
        if (whiteBg) {{
          ctx.fillStyle = '#FFFFFF';
          ctx.fillRect(0, 0, c.width, c.height);
        }}
        ctx.drawImage(img, 0, 0, c.width, c.height);
        const a = document.createElement('a');
        a.download = whiteBg ? 'poster_sec4_gap_strip_v3_white.png' : 'poster_sec4_gap_strip_v3_transparent.png';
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

print(f"[SUCCESS] SVG saved -> {svg_path}")
print(f"[SUCCESS] Preview & 2400x800 PNG exporter ready -> {html_path}")
