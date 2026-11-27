(() => {
  "use strict";

  // Audited ext-v2.0 Cohort Dataset (Phenotype-Callable Complete Cases)
  const COHORTS = {
    ITU: {
      name: "Telugu (ITU)",
      note: "South Asian sub-cohort (n = 89 phenotype-callable)",
      n: 89,
      atorva: {
        "40": { k: 1, pct: 1.12, ci: "0.2–6.09%", ratio: "1 in 89 genomes",
                text: "At standard 40 mg atorvastatin, CPIC guidelines only flag severe Poor Function. Dual-drug alerts stay rare (1.12%)." },
        "80": { k: 7, pct: 7.87, ci: "3.86–15.36%", ratio: "About 1 in 13 genomes",
                text: "Highest alert burden across South Asian cohorts: escalating to 80 mg triggers CPIC dose caps for Decreased Function carriers, jumping 7× higher than 40 mg." }
      },
      rosuva: {
        "20": { k: 0, pct: 0.00, ci: "0.0–4.14%", ratio: "0 in 89 genomes",
                text: "CPIC Table 5 requires concurrent ABCG2 and SLCO1B1 loss to restrict 20 mg rosuvastatin — zero ITU genomes hit this threshold." },
        "40": { k: 1, pct: 1.12, ci: "0.2–6.09%", ratio: "1 in 89 genomes",
                text: "Even at maximal 40 mg rosuvastatin, dual alerts remain far narrower than atorvastatin 80 mg (1.12% vs 7.87%)." }
      }
    },
    GIH: {
      name: "Gujarati (GIH)",
      note: "South Asian sub-cohort (n = 86 phenotype-callable)",
      n: 86,
      atorva: {
        "40": { k: 0, pct: 0.00, ci: "0.0–4.28%", ratio: "0 in 86 genomes",
                text: "Zero dual-therapy alerts at standard 40 mg dosing." },
        "80": { k: 0, pct: 0.00, ci: "0.0–4.28%", ratio: "0 in 86 genomes",
                text: "Striking regional contrast: even at high-intensity 80 mg atorvastatin, 0% of Gujarati genomes trigger dual alerts (vs 7.87% in Telugu, Fisher p = 0.0139)." }
      },
      rosuva: {
        "20": { k: 0, pct: 0.00, ci: "0.0–4.28%", ratio: "0 in 86 genomes", text: "Zero dual-therapy alerts at 20 mg rosuvastatin." },
        "40": { k: 0, pct: 0.00, ci: "0.0–4.28%", ratio: "0 in 86 genomes", text: "Zero dual-therapy alerts at 40 mg rosuvastatin." }
      }
    },
    BEB: {
      name: "Bengali (BEB)",
      note: "South Asian sub-cohort (n = 76 phenotype-callable)",
      n: 76,
      atorva: {
        "40": { k: 0, pct: 0.00, ci: "0.0–4.81%", ratio: "0 in 76 genomes",
                text: "At 40 mg, zero Bengali genomes trigger dual-drug alerts — making genetic risk appear absent if only 40 mg is evaluated." },
        "80": { k: 5, pct: 6.58, ci: "2.84–14.49%", ratio: "About 1 in 15 genomes",
                text: "At 80 mg atorvastatin, dual alerts surge from 0% to 6.58% because heterozygous SLCO1B1 Decreased Function becomes dose-limited." }
      },
      rosuva: {
        "20": { k: 0, pct: 0.00, ci: "0.0–4.81%", ratio: "0 in 76 genomes", text: "Zero dual-therapy alerts at 20 mg rosuvastatin." },
        "40": { k: 0, pct: 0.00, ci: "0.0–4.81%", ratio: "0 in 76 genomes", text: "Zero dual-therapy alerts at 40 mg rosuvastatin." }
      }
    },
    STU: {
      name: "Sri Lankan Tamil (STU)",
      note: "South Asian sub-cohort (n = 91 phenotype-callable)",
      n: 91,
      atorva: {
        "40": { k: 0, pct: 0.00, ci: "0.0–4.05%", ratio: "0 in 91 genomes",
                text: "At 40 mg, zero Tamil genomes trigger dual alerts under CPIC 2022 criteria." },
        "80": { k: 5, pct: 5.49, ci: "2.37–12.22%", ratio: "About 1 in 18 genomes",
                text: "Escalating to 80 mg reveals 5.49% dual-drug alerts across CYP2C19 and SLCO1B1." }
      },
      rosuva: {
        "20": { k: 0, pct: 0.00, ci: "0.0–4.05%", ratio: "0 in 91 genomes", text: "Zero dual-therapy alerts at 20 mg rosuvastatin." },
        "40": { k: 1, pct: 1.10, ci: "0.19–5.96%", ratio: "1 in 91 genomes", text: "1.10% dual alert at maximal 40 mg rosuvastatin." }
      }
    },
    PJL: {
      name: "Punjabi (PJL)",
      note: "South Asian sub-cohort (n = 89 phenotype-callable)",
      n: 89,
      atorva: {
        "40": { k: 1, pct: 1.12, ci: "0.2–6.09%", ratio: "1 in 89 genomes",
                text: "Only 1 genome carries severe SLCO1B1 Poor Function triggering an alert at 40 mg." },
        "80": { k: 4, pct: 4.49, ci: "1.76–10.99%", ratio: "About 1 in 22 genomes",
                text: "Alert rate quadruples at 80 mg atorvastatin as Decreased Function carriers cross the CPIC dose cap." }
      },
      rosuva: {
        "20": { k: 0, pct: 0.00, ci: "0.0–4.14%", ratio: "0 in 89 genomes", text: "Zero dual-therapy alerts at 20 mg rosuvastatin." },
        "40": { k: 1, pct: 1.12, ci: "0.2–6.09%", ratio: "1 in 89 genomes", text: "1.12% dual alert at maximal 40 mg rosuvastatin." }
      }
    },
    SAS: {
      name: "South Asian Pooled (All 5 Cohorts)",
      note: "Combined SAS reference (n = 431 phenotype-callable of 489)",
      n: 431,
      atorva: {
        "40": { k: 2, pct: 0.46, ci: "0.13–1.68%", ratio: "1 in 216 genomes",
                text: "At standard 40 mg, dual alerts look negligible (0.46%) because CPIC permits 40 mg for Decreased Function. Pooling also hides regional spikes." },
        "80": { k: 21, pct: 4.87, ci: "3.21–7.33%", ratio: "About 1 in 21 genomes",
                text: "A 10.6-fold statistically significant jump (OR = 10.99, Fisher p = 5.38e-05) over 40 mg — driven purely by intended statin dose, not changed DNA." }
      },
      rosuva: {
        "20": { k: 0, pct: 0.00, ci: "0.0–0.88%", ratio: "0 in 431 genomes", text: "Zero pooled South Asian genomes trigger dual alerts at 20 mg rosuvastatin." },
        "40": { k: 3, pct: 0.70, ci: "0.24–2.03%", ratio: "1 in 144 genomes", text: "Even at maximal 40 mg rosuvastatin, dual alerts remain 7× lower than 80 mg atorvastatin." }
      }
    },
    EUR: {
      name: "European Comparator (EUR)",
      note: "5 European cohorts (n = 499 phenotype-callable of 503)",
      n: 499,
      atorva: {
        "40": { k: 1, pct: 0.20, ci: "0.04–1.13%", ratio: "1 in 499 genomes",
                text: "Like South Asians, European alerts are minimal at 40 mg (0.20%)." },
        "80": { k: 35, pct: 7.01, ci: "5.09–9.60%", ratio: "About 1 in 14 genomes",
                text: "Europeans show a 35-fold jump at 80 mg (7.01% vs 4.87% pooled SAS; p = 0.21 n.s.), proving total risk is comparable while intra-SAS regional spread is dramatic." }
      },
      rosuva: {
        "20": { k: 1, pct: 0.20, ci: "0.04–1.13%", ratio: "1 in 499 genomes", text: "0.20% dual alert at 20 mg rosuvastatin." },
        "40": { k: 3, pct: 0.60, ci: "0.20–1.75%", ratio: "1 in 166 genomes", text: "0.60% dual alert at 40 mg rosuvastatin — nearly identical to South Asians (0.70%)." }
      }
    }
  };

  // The 4 Essential Markers
  const MARKERS = [
    {
      short: "CYP2C19 *2",
      rsid: "rs4244285",
      gene: "CYP2C19",
      drug: "Clopidogrel (Blood Thinner)",
      coord: "chr10:94781859 · c.681G>A",
      plain: "Stops the liver enzyme from activating clopidogrel — the #1 most common loss-of-function variant in South Asians (35.8% allele frequency).",
      sci: "Creates an aberrant splice site in Exon 5 (frameshift → non-functional enzyme). Drives 56.8% clopidogrel actionability in SAS.",
      color: 0x2dd4bf,
      posNorm: 0.18
    },
    {
      short: "CYP2C19 *3",
      rsid: "rs4986893",
      gene: "CYP2C19",
      drug: "Clopidogrel (Blood Thinner)",
      coord: "chr10:94780653 · c.636G>A",
      plain: "Cuts the CYP2C19 enzyme short before it can work — absent in Europeans (0%) but present in South Asians (1.2%), making it vital for local panels.",
      sci: "Introduces a premature stop codon (Trp212Ter) in Exon 4, eliminating the catalytic heme-binding domain.",
      color: 0x2dd4bf,
      posNorm: 0.38
    },
    {
      short: "SLCO1B1 *5",
      rsid: "rs4149056",
      gene: "SLCO1B1",
      drug: "Atorvastatin (Cholesterol Drug)",
      coord: "chr12:21178615 · c.521T>C",
      plain: "Slows down the liver transporter that clears statins from blood — raising muscle-toxicity risk specifically when doctors prescribe high-dose 80 mg atorvastatin.",
      sci: "Missense change (Val174Ala) in OATP1B1 transporter. Triggers the 10.6-fold dose-dependent alert jump at 80 mg.",
      color: 0xfb7185,
      posNorm: 0.62
    },
    {
      short: "ABCG2 Q141K",
      rsid: "rs2231142",
      gene: "ABCG2",
      drug: "Rosuvastatin (Cholesterol Drug)",
      coord: "chr4:88131171 · c.421C>A",
      plain: "Weakens the cellular efflux pump that exports rosuvastatin — governs CPIC Table 5 dosing caps alongside SLCO1B1.",
      sci: "Missense change (Gln141Lys) destabilizing the nucleotide-binding domain dimer (~9.7% allele frequency in SAS).",
      color: 0x38bdf8,
      posNorm: 0.84
    }
  ];

  // App State
  const state = {
    theme: localStorage.getItem("avs_theme") || "dark",
    cohort: "ITU",
    drug: "atorva",
    dose: "80",
    helixMode: "panel",
    phaseMode: "off",
    selectedMarker: 2
  };

  // Apply initial theme attribute to <html>
  document.documentElement.setAttribute("data-theme", state.theme);

  // =========================================================================
  // THEME SWITCHER LOGIC
  // =========================================================================
  const themeBtn = document.getElementById("themeBtn");
  const themeIcon = document.getElementById("themeIcon");
  const themeLabel = document.getElementById("themeLabel");

  function updateThemeUI() {
    const isDark = state.theme === "dark";
    document.documentElement.setAttribute("data-theme", state.theme);
    themeIcon.textContent = isDark ? "☀️" : "🌙";
    themeLabel.textContent = isDark ? "Light Mode" : "Dark Mode";
    localStorage.setItem("avs_theme", state.theme);

    // Recalibrate Three.js Scene for the active theme
    updateThreeTheme(isDark);
  }

  themeBtn.addEventListener("click", () => {
    state.theme = state.theme === "dark" ? "light" : "dark";
    updateThemeUI();
  });

  // =========================================================================
  // LEFT PANEL RENDERING
  // =========================================================================
  function renderLeftPanel() {
    document.querySelectorAll(".cohort-tile").forEach(btn => {
      btn.classList.toggle("active", btn.dataset.cohort === state.cohort);
    });

    document.querySelectorAll(".drug-tab").forEach(btn => {
      btn.classList.toggle("active", btn.dataset.drug === state.drug);
    });

    const doseBtns = document.getElementById("doseBtns");
    if (state.drug === "atorva") {
      if (state.dose !== "40" && state.dose !== "80") state.dose = "80";
      doseBtns.innerHTML = `
        <button class="dose-btn ${state.dose === "40" ? "active" : ""}" data-dose="40" type="button">
          <span class="d-mg">40 mg</span><span class="d-sub">Standard dose</span>
        </button>
        <button class="dose-btn ${state.dose === "80" ? "active-alert" : ""}" data-dose="80" type="button">
          <span class="d-mg">80 mg</span><span class="d-sub">High-intensity dose</span>
        </button>`;
    } else {
      if (state.dose !== "20" && state.dose !== "40") state.dose = "40";
      doseBtns.innerHTML = `
        <button class="dose-btn ${state.dose === "20" ? "active" : ""}" data-dose="20" type="button">
          <span class="d-mg">20 mg</span><span class="d-sub">Moderate-high dose</span>
        </button>
        <button class="dose-btn ${state.dose === "40" ? "active-alert" : ""}" data-dose="40" type="button">
          <span class="d-mg">40 mg</span><span class="d-sub">Maximal dose</span>
        </button>`;
    }

    doseBtns.querySelectorAll(".dose-btn").forEach(b => {
      b.onclick = () => { state.dose = b.dataset.dose; renderLeftPanel(); };
    });

    const c = COHORTS[state.cohort];
    const d = c[state.drug][state.dose];
    const isHigh = d.pct >= 4.0;
    const card = document.getElementById("resultCard");
    card.className = "result-card " + (isHigh ? "is-high" : "is-low");

    const drugLabel = state.drug === "atorva" ? `Atorvastatin ${state.dose} mg` : `Rosuvastatin ${state.dose} mg`;
    card.innerHTML = `
      <div class="res-top">
        <div>
          <span class="kicker">${c.name} · CLOPIDOGREL + ${drugLabel.toUpperCase()}</span>
          <div class="res-big" style="color:${isHigh ? "var(--crimson)" : "var(--teal)"}">${d.pct.toFixed(2)}%</div>
        </div>
        <span class="res-friendly" style="color:${isHigh ? "var(--crimson)" : "var(--teal)"}">${d.ratio}</span>
      </div>
      <p class="res-interp">${d.text}</p>
      <p class="res-meta">
        Exact benchmark count: <strong>${d.k} / ${c.n}</strong> phenotype-callable genomes (95% Wilson CI: ${d.ci}) · ${c.note}
      </p>`;

    const sasOrder = ["ITU", "BEB", "STU", "PJL", "GIH"];
    document.getElementById("miniBars").innerHTML = sasOrder.map(code => {
      const pct = COHORTS[code].atorva["80"].pct;
      const w = Math.max(pct * 10, pct > 0 ? 4 : 0);
      const sel = state.cohort === code ? "mb-selected" : "";
      return `
        <div class="mb-row ${sel}" data-pick="${code}">
          <span class="mb-name">${COHORTS[code].name.split(" ")[0]} (${code})</span>
          <div class="mb-track"><div class="mb-fill" style="width:${w}%"></div></div>
          <span class="mb-val">${pct.toFixed(2)}%</span>
        </div>`;
    }).join("");

    document.querySelectorAll("#miniBars .mb-row").forEach(row => {
      row.onclick = () => {
        state.cohort = row.dataset.pick;
        state.drug = "atorva";
        state.dose = "80";
        renderLeftPanel();
      };
    });
  }

  document.querySelectorAll(".cohort-tile").forEach(btn => {
    btn.addEventListener("click", () => {
      state.cohort = btn.dataset.cohort;
      renderLeftPanel();
    });
  });

  document.querySelectorAll(".drug-tab").forEach(btn => {
    btn.addEventListener("click", () => {
      state.drug = btn.dataset.drug;
      state.dose = state.drug === "atorva" ? "80" : "40";
      renderLeftPanel();
    });
  });

  // =========================================================================
  // MARKER PILLS & EXPLANATION
  // =========================================================================
  function renderMarkerUI() {
    const pills = document.getElementById("markerPills");
    pills.innerHTML = MARKERS.map((m, i) => `
      <button class="mpill ${i === state.selectedMarker ? "active" : ""}" data-midx="${i}" type="button">
        ${m.short}
      </button>`).join("");

    pills.querySelectorAll(".mpill").forEach(b => {
      b.onclick = () => {
        state.selectedMarker = Number(b.dataset.midx);
        renderMarkerUI();
        highlightMarkers();
      };
    });

    const m = MARKERS[state.selectedMarker];
    document.getElementById("markerCard").innerHTML = `
      <div class="mc-head">
        <span class="mc-title">${m.short} <span style="color:var(--ink-muted);font-weight:500">(${m.rsid}) · ${m.drug}</span></span>
        <span class="mc-coord">${m.coord}</span>
      </div>
      <p class="mc-plain"><strong>In plain terms:</strong> ${m.plain}</p>
      <p class="mc-sci"><strong>Molecular mechanism:</strong> ${m.sci}</p>`;
  }

  // =========================================================================
  // THREE.JS 3D DNA HELIX (THEME-ADAPTIVE)
  // =========================================================================
  const container = document.getElementById("threeContainer");
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(state.theme === "dark" ? 0x111115 : 0xf1f5f9);

  const camera = new THREE.PerspectiveCamera(40, container.clientWidth / container.clientHeight, 0.1, 100);
  camera.position.set(0, 0, 18.5);

  const renderer = new THREE.WebGLRenderer({ antialias: true });
  renderer.setSize(container.clientWidth, container.clientHeight);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  container.appendChild(renderer.domElement);

  const ambLight = new THREE.AmbientLight(0xffffff, state.theme === "dark" ? 0.8 : 0.95);
  scene.add(ambLight);
  const keyLight = new THREE.DirectionalLight(0xffffff, 0.95);
  keyLight.position.set(10, 14, 20);
  scene.add(keyLight);
  const rimLight = new THREE.DirectionalLight(0x38bdf8, 0.45);
  rimLight.position.set(-12, -8, -10);
  scene.add(rimLight);

  const helixGroup = new THREE.Group();
  scene.add(helixGroup);

  const turns = 2.4;
  const height = 13.8;
  const radius = 2.4;
  const numRungs = 52;
  const strand1Pts = [];
  const strand2Pts = [];

  const rungMat = new THREE.MeshPhongMaterial({
    color: state.theme === "dark" ? 0x3f3f4a : 0xcbd5e1
  });

  for (let i = 0; i < numRungs; i++) {
    const t = i / (numRungs - 1);
    const angle = t * Math.PI * 2 * turns;
    const y = (t - 0.5) * height;
    const p1 = new THREE.Vector3(Math.cos(angle) * radius, y, Math.sin(angle) * radius);
    const p2 = new THREE.Vector3(Math.cos(angle + Math.PI) * radius, y, Math.sin(angle + Math.PI) * radius);
    strand1Pts.push(p1);
    strand2Pts.push(p2);

    const dist = p1.distanceTo(p2);
    const cyl = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, dist, 8), rungMat);
    cyl.position.copy(p1).lerp(p2, 0.5);
    cyl.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), p2.clone().sub(p1).normalize());
    helixGroup.add(cyl);
  }

  const curve1 = new THREE.CatmullRomCurve3(strand1Pts);
  const curve2 = new THREE.CatmullRomCurve3(strand2Pts);

  const tube1Mat = new THREE.MeshPhongMaterial({
    color: state.theme === "dark" ? 0x71717a : 0x64748b
  });
  const tube2Mat = new THREE.MeshPhongMaterial({
    color: state.theme === "dark" ? 0x52525b : 0x94a3b8
  });

  const tube1 = new THREE.Mesh(new THREE.TubeGeometry(curve1, 72, 0.095, 8, false), tube1Mat);
  const tube2 = new THREE.Mesh(new THREE.TubeGeometry(curve2, 72, 0.095, 8, false), tube2Mat);
  helixGroup.add(tube1, tube2);

  // 4 Essential Panel Markers
  const panelGeo = new THREE.SphereGeometry(0.36, 20, 20);
  const markerMeshes = [];
  MARKERS.forEach((m, idx) => {
    const mat = new THREE.MeshStandardMaterial({
      color: m.color,
      emissive: m.color,
      emissiveIntensity: 0.7,
      roughness: 0.25
    });
    const mesh = new THREE.Mesh(panelGeo, mat);
    mesh.position.copy(curve1.getPointAt(m.posNorm));
    mesh.userData = { markerIdx: idx };
    helixGroup.add(mesh);
    markerMeshes.push(mesh);
  });

  // 67 Dropped Sequencing Sites (Bright Amber)
  const extraGeo = new THREE.SphereGeometry(0.20, 14, 14);
  const extraMat = new THREE.MeshStandardMaterial({
    color: 0xfbbf24,
    emissive: 0xd97706,
    emissiveIntensity: 0.65,
    roughness: 0.3
  });
  const extra71Meshes = [];
  for (let j = 0; j < 67; j++) {
    const frac = 0.03 + (j / 66) * 0.94;
    const curve = j % 2 === 0 ? curve1 : curve2;
    const pt = curve.getPointAt(frac);
    const outward = new THREE.Vector3(pt.x, 0, pt.z).normalize().multiplyScalar(0.18);
    const dot = new THREE.Mesh(extraGeo, extraMat);
    dot.position.copy(pt).add(outward);
    dot.visible = false;
    helixGroup.add(dot);
    extra71Meshes.push(dot);
  }

  // Phase Partner SLCO1B1 *37
  const phase37Mat = new THREE.MeshStandardMaterial({
    color: 0xfde047,
    emissive: 0xeab308,
    emissiveIntensity: 0.9,
    roughness: 0.2
  });
  const phase37Mesh = new THREE.Mesh(new THREE.SphereGeometry(0.34, 20, 20), phase37Mat);
  const posCis = curve1.getPointAt(0.55);
  const posTrans = curve2.getPointAt(0.55);
  phase37Mesh.position.copy(posTrans);
  phase37Mesh.visible = false;
  helixGroup.add(phase37Mesh);

  let phaseTargetPos = posTrans.clone();

  function highlightMarkers() {
    markerMeshes.forEach((mesh, i) => {
      const isSel = i === state.selectedMarker;
      mesh.scale.setScalar(isSel ? 1.38 : 0.95);
      mesh.material.emissiveIntensity = isSel ? 1.1 : 0.45;
    });
  }

  // Theme adapter for Three.js
  function updateThreeTheme(isDark) {
    scene.background.setHex(isDark ? 0x111115 : 0xf1f5f9);
    rungMat.color.setHex(isDark ? 0x3f3f4a : 0xcbd5e1);
    tube1Mat.color.setHex(isDark ? 0x71717a : 0x64748b);
    tube2Mat.color.setHex(isDark ? 0x52525b : 0x94a3b8);
    ambLight.intensity = isDark ? 0.8 : 1.0;
  }

  // Drag-to-rotate & zoom
  let dragging = false, px = 0, py = 0, autoSpin = true;
  container.addEventListener("mousedown", e => {
    dragging = true; px = e.clientX; py = e.clientY; autoSpin = false;
  });
  window.addEventListener("mouseup", () => { dragging = false; });
  window.addEventListener("mousemove", e => {
    if (!dragging) return;
    helixGroup.rotation.y += (e.clientX - px) * 0.008;
    helixGroup.rotation.x += (e.clientY - py) * 0.006;
    px = e.clientX; py = e.clientY;
  });
  container.addEventListener("wheel", e => {
    e.preventDefault();
    camera.position.z = Math.min(25, Math.max(12, camera.position.z + e.deltaY * 0.01));
  }, { passive: false });

  // Raycasting click
  const raycaster = new THREE.Raycaster();
  const pointer = new THREE.Vector2();
  container.addEventListener("click", e => {
    const rect = container.getBoundingClientRect();
    pointer.x = ((e.clientX - rect.left) / container.clientWidth) * 2 - 1;
    pointer.y = -((e.clientY - rect.top) / container.clientHeight) * 2 + 1;
    raycaster.setFromCamera(pointer, camera);
    const hits = raycaster.intersectObjects(markerMeshes);
    if (hits.length > 0) {
      state.selectedMarker = hits[0].object.userData.markerIdx;
      renderMarkerUI();
      highlightMarkers();
    }
  });

  function animate() {
    requestAnimationFrame(animate);
    if (autoSpin) helixGroup.rotation.y += 0.0045;
    if (phase37Mesh.visible) {
      phase37Mesh.position.lerp(phaseTargetPos, 0.12);
    }
    renderer.render(scene, camera);
  }
  animate();

  window.addEventListener("resize", () => {
    camera.aspect = container.clientWidth / container.clientHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(container.clientWidth, container.clientHeight);
  });

  // Mode toggles
  document.querySelectorAll("#helixModeBtns .mode-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      state.helixMode = btn.dataset.hmode;
      document.querySelectorAll("#helixModeBtns .mode-btn").forEach(b => b.classList.toggle("active", b === btn));
      const showAll = state.helixMode === "all71";
      extra71Meshes.forEach(m => { m.visible = showAll; });
      document.getElementById("legExtra71").classList.toggle("hidden", !showAll);
      document.getElementById("phaseNote").innerHTML = showAll
        ? `<strong>Full Sequencing View:</strong> 71 core gene positions evaluated across 3 genes (67 amber sites dropped by compression).`
        : `<strong>Compressed Panel View:</strong> Just 4 essential markers preserve 80.91% SAS actionability (matching the 5-marker standard).`;
    });
  });

  // Phasing toggles
  document.querySelectorAll(".ppill").forEach(btn => {
    btn.addEventListener("click", () => {
      state.phaseMode = btn.dataset.ph;
      document.querySelectorAll(".ppill").forEach(b => b.classList.toggle("active", b === btn));
      const note = document.getElementById("phaseNote");
      const leg37 = document.getElementById("legPhase37");

      if (state.phaseMode === "off") {
        phase37Mesh.visible = false;
        leg37.classList.add("hidden");
        note.innerHTML = `Watch how 4 targeted sites replace 71 full-gene sites.`;
      } else if (state.phaseMode === "trans") {
        state.selectedMarker = 2;
        renderMarkerUI(); highlightMarkers();
        phase37Mesh.visible = true;
        leg37.classList.remove("hidden");
        phaseTargetPos = posTrans.clone();
        note.innerHTML = `<strong>Trans (*5/*37):</strong> Yellow *37 sits on the <em>opposite</em> strand from Red *5 → CPIC Activity Score = <strong>0.5 (Decreased)</strong>.`;
      } else {
        state.selectedMarker = 2;
        renderMarkerUI(); highlightMarkers();
        phase37Mesh.visible = true;
        leg37.classList.remove("hidden");
        phaseTargetPos = posCis.clone();
        note.innerHTML = `<strong>Cis (*15/*1):</strong> Yellow *37 jumps to the <em>same</em> strand as Red *5 → CPIC Score stays <strong>0.5</strong> (<strong>0.00% SAS phenotype shift!</strong>).`;
      }
    });
  });

  // Slot code & modals
  const slotBadge = document.getElementById("slotBadge");
  const savedSlot = localStorage.getItem("avs_slot_code");
  if (savedSlot) slotBadge.textContent = `Slot #${savedSlot}`;
  slotBadge.addEventListener("click", () => {
    const val = prompt("Enter your Aavishkar Registration Slot Number (blank to clear):", savedSlot || "");
    if (val === null) return;
    const clean = val.trim();
    if (clean) {
      localStorage.setItem("avs_slot_code", clean);
      slotBadge.textContent = `Slot #${clean}`;
    } else {
      localStorage.removeItem("avs_slot_code");
      slotBadge.textContent = "Slot #—";
    }
  });

  const openModal = id => document.getElementById(id).classList.remove("hidden");
  const closeModal = id => document.getElementById(id).classList.add("hidden");

  document.getElementById("missingBtn").onclick = () => openModal("missingModal");
  document.getElementById("evidenceBtn").onclick = () => openModal("evidenceModal");
  document.querySelectorAll("[data-close]").forEach(btn => {
    btn.onclick = () => closeModal(btn.dataset.close);
  });
  document.querySelectorAll(".modal-bg").forEach(bg => {
    bg.addEventListener("click", e => { if (e.target === bg) bg.classList.add("hidden"); });
  });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape") document.querySelectorAll(".modal-bg").forEach(m => m.classList.add("hidden"));
  });

  // Initial Render
  updateThemeUI();
  renderLeftPanel();
  renderMarkerUI();
  highlightMarkers();
})();
