// Gimbalabs Public Brand Kit: Interactive Portal Logic (MIT License)
(() => {
  const VECTOR_DATA = {"markPath": "M 105.54 46.00 L 102.04 55.39 L 112.54 74.81 L 106.31 82.94 L 109.69 74.82 L 98.98 57.42 L 79.03 57.42 L 69.73 74.62 L 79.65 90.74 L 99.90 90.74 L 105.54 84.28 L 102.76 92.40 L 113.93 113.06 L 101.05 134.00 L 76.92 133.66 L 70.03 118.46 L 78.70 130.56 L 98.90 130.28 L 108.20 113.06 L 98.28 96.95 L 76.07 96.95 L 64.00 74.62 L 76.88 53.70 L 99.17 53.70 Z", "wordPaths": ["M 149.72 68.33 L 149.72 86.55 C 149.72 93.10 145.58 96.58 139.53 96.58 C 138.64 96.58 137.74 96.50 136.86 96.34 C 135.97 96.18 135.11 95.93 134.27 95.60 C 133.44 95.27 132.64 94.86 131.88 94.38 C 131.12 93.90 130.41 93.34 129.76 92.72 L 132.16 89.70 C 134.15 91.32 136.30 92.60 139.29 92.60 C 142.89 92.60 145.37 90.70 145.37 86.80 L 145.37 85.35 C 143.80 87.22 141.31 88.25 138.50 88.25 C 132.82 88.25 128.60 84.07 128.60 78.07 C 128.60 72.06 132.87 67.88 138.50 67.88 C 141.60 67.88 144.21 69.12 145.70 71.23 L 145.70 68.33 L 149.72 68.33 Z M 145.41 78.02 C 145.41 73.59 142.35 71.77 139.29 71.77 C 135.81 71.77 133.07 74.26 133.07 78.06 C 133.07 81.92 135.81 84.44 139.29 84.44 C 142.39 84.44 145.41 82.46 145.41 78.02 Z", "M 156.06 60.76 C 156.07 59.98 156.39 59.24 156.95 58.70 C 157.50 58.16 158.24 57.86 159.02 57.86 C 159.79 57.86 160.54 58.16 161.09 58.70 C 161.64 59.24 161.96 59.98 161.98 60.76 C 161.95 61.52 161.63 62.25 161.08 62.78 C 160.52 63.31 159.79 63.61 159.02 63.61 C 158.25 63.61 157.51 63.31 156.96 62.78 C 156.41 62.25 156.09 61.52 156.06 60.76 Z M 156.85 68.33 L 161.19 68.33 L 161.19 88.67 L 156.85 88.67 L 156.85 68.33 Z", "M 198.84 75.95 L 198.84 88.67 L 194.45 88.67 L 194.45 76.57 C 194.45 73.76 192.87 71.85 190.23 71.85 C 187.58 71.85 185.75 73.80 185.75 76.37 L 185.75 88.67 L 181.40 88.67 L 181.40 76.57 C 181.40 73.76 179.75 71.85 177.14 71.85 C 174.49 71.85 172.66 73.76 172.66 76.57 L 172.66 88.67 L 168.32 88.67 L 168.32 68.33 L 172.37 68.33 L 172.37 70.24 C 173.78 68.75 175.81 67.88 178.26 67.88 C 181.15 67.88 183.22 69.12 184.42 71.07 C 184.84 70.56 185.31 70.10 185.82 69.69 C 186.34 69.29 186.90 68.95 187.49 68.67 C 188.09 68.40 188.71 68.19 189.35 68.06 C 189.99 67.92 190.64 67.86 191.30 67.88 C 196.10 67.88 198.84 71.19 198.84 75.95 Z", "M 226.83 78.52 C 226.83 84.57 222.65 89.12 216.89 89.12 C 213.91 89.12 211.30 87.92 209.77 85.85 L 209.77 88.67 L 205.71 88.67 L 205.71 57.61 L 210.06 57.61 L 210.06 70.82 C 211.59 68.96 214.04 67.88 216.85 67.88 C 222.65 67.88 226.83 72.48 226.83 78.52 Z M 222.36 78.48 C 222.36 74.55 219.63 71.85 216.15 71.85 C 213.08 71.85 210.02 73.92 210.02 78.52 C 210.02 83.16 213.13 85.15 216.15 85.15 C 219.67 85.15 222.36 82.41 222.36 78.48 Z", "M 248.82 76.37 L 248.82 88.67 L 244.77 88.67 L 244.77 86.39 C 243.32 88.13 241.08 89.12 238.26 89.12 C 234.00 89.12 231.18 86.76 231.18 83.24 C 231.18 79.68 234.12 77.45 238.68 77.45 L 244.44 77.45 L 244.44 76.12 C 244.44 73.30 242.86 71.77 240.09 71.77 C 237.73 71.77 236.07 72.89 234.46 74.80 L 231.93 72.23 C 234.04 69.25 237.06 67.88 240.50 67.88 C 245.39 67.88 248.82 70.74 248.82 76.37 Z M 244.43 80.96 L 244.43 80.59 L 239.22 80.59 C 236.90 80.59 235.61 81.42 235.61 83.08 C 235.61 84.86 237.19 85.77 239.18 85.77 C 242.03 85.77 244.43 83.74 244.43 80.96 L 244.43 80.96 Z", "M 255.36 57.61 L 259.71 57.61 L 259.71 88.67 L 255.36 88.67 L 255.36 57.61 Z", "M 282.98 76.37 L 282.98 88.67 L 278.93 88.67 L 278.93 86.39 C 277.48 88.13 275.24 89.12 272.43 89.12 C 268.16 89.12 265.34 86.76 265.34 83.24 C 265.34 79.68 268.28 77.45 272.84 77.45 L 278.60 77.45 L 278.60 76.12 C 278.60 73.30 277.02 71.77 274.25 71.77 C 271.89 71.77 270.23 72.89 268.62 74.80 L 266.09 72.23 C 268.20 69.25 271.22 67.88 274.66 67.88 C 279.55 67.88 282.98 70.74 282.98 76.37 Z M 278.60 80.96 L 278.60 80.59 L 273.38 80.59 C 271.06 80.59 269.78 81.42 269.78 83.08 C 269.78 84.86 271.35 85.77 273.34 85.77 C 276.19 85.77 278.60 83.74 278.60 80.96 L 278.60 80.96 Z", "M 310.64 78.52 C 310.64 84.57 306.46 89.12 300.71 89.12 C 297.72 89.12 295.11 87.92 293.58 85.85 L 293.58 88.67 L 289.52 88.67 L 289.52 57.61 L 293.87 57.61 L 293.87 70.82 C 295.40 68.96 297.85 67.88 300.66 67.88 C 306.46 67.88 310.64 72.48 310.64 78.52 Z M 306.17 78.48 C 306.17 74.55 303.44 71.85 299.96 71.85 C 296.90 71.85 293.83 73.92 293.83 78.52 C 293.83 83.16 296.94 85.15 299.96 85.15 C 303.48 85.15 306.17 82.41 306.17 78.48 L 306.17 78.48 Z", "M 314.20 85.19 L 316.68 82.46 C 318.30 84.15 320.08 85.35 322.40 85.35 C 324.18 85.35 325.67 84.61 325.67 83.08 C 325.67 81.75 324.47 81.21 322.81 80.55 L 320.74 79.68 C 317.47 78.31 315.44 76.82 315.44 73.76 C 315.44 69.99 318.59 67.88 322.61 67.88 C 325.55 67.88 327.95 69.00 329.65 71.03 L 327.29 73.72 C 326.98 73.40 326.64 73.10 326.28 72.85 C 325.91 72.59 325.52 72.37 325.12 72.20 C 324.71 72.02 324.28 71.88 323.85 71.79 C 323.41 71.70 322.97 71.65 322.52 71.65 C 320.91 71.65 319.75 72.27 319.75 73.59 C 319.75 74.67 320.58 75.21 322.44 76.00 L 324.39 76.78 C 328.07 78.32 329.94 79.93 329.94 82.91 C 329.94 87.01 326.46 89.12 322.40 89.12 C 321.61 89.14 320.83 89.06 320.06 88.89 C 319.29 88.72 318.54 88.47 317.83 88.13 C 317.13 87.79 316.46 87.36 315.85 86.87 C 315.23 86.37 314.68 85.81 314.20 85.19 Z"], "hexR": 22.11, "anchorCx": 88.9899, "anchorCy": 74.6707};

  const toastEl = document.getElementById('copy-toast');
  let toastTimer = null;

  function showToast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.classList.add('visible');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove('visible'), 2200);
  }

  async function copyText(value, label) {
    try {
      await navigator.clipboard.writeText(value);
      showToast(`Copied ${label}: ${value}`);
    } catch (_err) {
      const ta = document.createElement('textarea');
      ta.value = value;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand('copy');
      ta.remove();
      showToast(`Copied ${label}`);
    }
  }

  // 1. Click-to-copy buttons (Hex, RGB, CSS tokens, Font snippets)
  document.querySelectorAll('[data-copy]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const val = btn.getAttribute('data-copy') || '';
      const label = btn.getAttribute('data-label') || 'value';
      copyText(val, label);
    });
  });

  // 2. Logo Stage Surface Switcher
  const stageButtons = document.querySelectorAll('[data-logo-bg]');
  const logoStages = document.querySelectorAll('.logo-stage');
  stageButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      const mode = btn.getAttribute('data-logo-bg');
      stageButtons.forEach((b) => {
        const active = b === btn;
        b.classList.toggle('active', active);
        b.setAttribute('aria-pressed', String(active));
      });
      logoStages.forEach((stage) => {
        const defBg = stage.getAttribute('data-default-bg') || 'bg-dark';
        stage.classList.remove('bg-dark', 'bg-paper', 'bg-white');
        if (mode === 'recommended') {
          stage.classList.add(defBg);
        } else {
          stage.classList.add(`bg-${mode}`);
        }
      });
    });
  });

  // 3. Live Typography Tester
  const typeStage = document.getElementById('live-type-stage');
  const fontSelect = document.getElementById('tester-font');
  const weightSelect = document.getElementById('tester-weight');
  const sizeRange = document.getElementById('tester-size');
  const sizeReadout = document.getElementById('tester-size-val');

  function updateTypeTester() {
    if (!typeStage) return;
    const fam = fontSelect ? fontSelect.value : 'Cera Pro';
    const wt = weightSelect ? weightSelect.value : '700';
    const sz = sizeRange ? sizeRange.value : '30';
    typeStage.style.fontFamily = fam === 'Geist Mono'
      ? "'Geist Mono', monospace"
      : fam === 'Geist'
        ? "'Geist', sans-serif"
        : "'Cera Pro', 'Geist', sans-serif";
    typeStage.style.fontWeight = wt;
    typeStage.style.fontSize = `${sz}px`;
    if (sizeReadout) sizeReadout.textContent = `${sz}px`;
  }

  [fontSelect, weightSelect, sizeRange].forEach((ctrl) => {
    if (ctrl) ctrl.addEventListener('input', updateTypeTester);
  });

  // 4. Motion Sting Player Mode Switcher
  const stingVideo = document.getElementById('sting-video');
  const videoStage = document.getElementById('video-stage');
  const videoTabs = document.querySelectorAll('[data-sting-src]');
  const replayBtn = document.getElementById('sting-replay');

  videoTabs.forEach((tab) => {
    tab.addEventListener('click', () => {
      const src = tab.getAttribute('data-sting-src');
      const isAlpha = tab.getAttribute('data-sting-alpha') === 'true';
      videoTabs.forEach((t) => {
        const active = t === tab;
        t.classList.toggle('active', active);
        t.setAttribute('aria-pressed', String(active));
      });
      if (videoStage) videoStage.classList.toggle('checker', isAlpha);
      if (stingVideo && src) {
        stingVideo.src = src;
        stingVideo.currentTime = 0;
        stingVideo.play().catch(() => {});
      }
    });
  });

  if (replayBtn && stingVideo) {
    replayBtn.addEventListener('click', () => {
      stingVideo.currentTime = 0;
      stingVideo.play().catch(() => {});
    });
  }

  // 5. Open Spaces 1200x675 Canvas Card Studio
  const canvas = document.getElementById('card-canvas');
  const inputs = {
    theme: document.getElementById('cs-theme'),
    badge: document.getElementById('cs-badge'),
    kicker: document.getElementById('cs-kicker'),
    line1: document.getElementById('cs-line1'),
    line2: document.getElementById('cs-line2'),
    sub: document.getElementById('cs-sub'),
    datetime: document.getElementById('cs-datetime'),
    host: document.getElementById('cs-host'),
    url: document.getElementById('cs-url'),
  };
  const exportBtn = document.getElementById('cs-export-png');

  function drawAlignedHexLattice(ctx, w, h, strokeStyle, litCells) {
    const r = VECTOR_DATA.hexR;
    const anchorCx = VECTOR_DATA.anchorCx;
    const anchorCy = VECTOR_DATA.anchorCy;
    const dx = 1.5 * r;
    const dy = Math.sqrt(3) * r;

    const traceCell = (col, row) => {
      const cx = anchorCx + col * dx;
      const cy = anchorCy + row * dy + (col % 2 !== 0 ? 0.5 * dy : 0);
      ctx.beginPath();
      for (let k = 0; k < 6; k++) {
        const ang = (Math.PI / 180) * (60 * k);
        const px = cx + r * Math.cos(ang);
        const py = cy + r * Math.sin(ang);
        if (k === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.closePath();
    };

    ctx.save();
    if (litCells && litCells.length) {
      litCells.forEach(([col, row, fillStyle]) => {
        traceCell(col, row);
        ctx.fillStyle = fillStyle;
        ctx.fill();
      });
    }

    const cMin = Math.floor((-anchorCx - 2 * r) / dx) - 1;
    const cMax = Math.ceil((w - anchorCx + 2 * r) / dx) + 1;
    const rMin = Math.floor((-anchorCy - 2 * dy) / dy) - 1;
    const rMax = Math.ceil((h - anchorCy + 2 * dy) / dy) + 1;

    ctx.strokeStyle = strokeStyle;
    ctx.lineWidth = 1.25;
    for (let c = cMin; c <= cMax; c++) {
      for (let rw = rMin; rw <= rMax; rw++) {
        traceCell(c, rw);
        ctx.stroke();
      }
    }
    ctx.restore();
  }

  function roundRect(ctx, x, y, w, h, rad) {
    ctx.beginPath();
    ctx.moveTo(x + rad, y);
    ctx.arcTo(x + w, y, x + w, y + h, rad);
    ctx.arcTo(x + w, y + h, x, y + h, rad);
    ctx.arcTo(x, y + h, x, y, rad);
    ctx.arcTo(x, y, x + w, y, rad);
    ctx.closePath();
  }

  function renderStudioCard() {
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const W = 1200;
    const H = 675;
    const isDark = !inputs.theme || inputs.theme.value === 'dark';

    ctx.clearRect(0, 0, W, H);

    if (isDark) {
      const bg = ctx.createLinearGradient(0, 0, W, H);
      bg.addColorStop(0, '#070E2B');
      bg.addColorStop(0.6, '#001E64');
      bg.addColorStop(1, '#032A79');
      ctx.fillStyle = bg;
      ctx.fillRect(0, 0, W, H);

      const glow = ctx.createRadialGradient(984, 324, 10, 984, 324, 520);
      glow.addColorStop(0, 'rgba(0, 220, 200, 0.16)');
      glow.addColorStop(1, 'rgba(0, 220, 200, 0)');
      ctx.fillStyle = glow;
      ctx.fillRect(0, 0, W, H);

      drawAlignedHexLattice(ctx, W, H, 'rgba(105, 198, 199, 0.125)', [
        [0, 0, 'rgba(0, 220, 200, 0.055)'],
        [0, 1, 'rgba(0, 220, 200, 0.055)'],
        [26, 4, 'rgba(0, 220, 200, 0.080)'],
        [26, 5, 'rgba(0, 220, 200, 0.055)'],
        [27, 4, 'rgba(0, 220, 200, 0.050)'],
        [27, 6, 'rgba(0, 220, 200, 0.040)'],
        [25, 5, 'rgba(0, 220, 200, 0.040)'],
        [28, 5, 'rgba(0, 220, 200, 0.070)'],
        [28, 6, 'rgba(0, 220, 200, 0.035)'],
      ]);
    } else {
      ctx.fillStyle = '#F8F7F2';
      ctx.fillRect(0, 0, W, H);
      drawAlignedHexLattice(ctx, W, H, 'rgba(0, 19, 91, 0.058)', [
        [0, 0, 'rgba(0, 133, 120, 0.035)'],
        [0, 1, 'rgba(0, 133, 120, 0.035)'],
        [26, 4, 'rgba(0, 133, 120, 0.048)'],
        [26, 5, 'rgba(0, 133, 120, 0.032)'],
        [27, 4, 'rgba(0, 133, 120, 0.030)'],
        [28, 5, 'rgba(0, 133, 120, 0.042)'],
      ]);
    }

    // Top-left official lockup (100% flush with cell(0,0) and cell(0,1) of the honeycomb lattice!)
    const markPath = new Path2D(VECTOR_DATA.markPath);
    ctx.fillStyle = isDark ? '#00DCC8' : '#008578';
    ctx.fill(markPath);

    ctx.fillStyle = isDark ? '#FFFFFF' : '#001E64';
    VECTOR_DATA.wordPaths.forEach((d) => {
      ctx.fill(new Path2D(d));
    });

    // Top-right Session Badge
    const badgeText = (inputs.badge?.value || 'OPEN SPACES').toUpperCase();
    ctx.font = '600 14px "Geist Mono", monospace';
    const badgeW = Math.max(196, ctx.measureText(badgeText).width + 44);
    const badgeX = 1136 - badgeW;
    roundRect(ctx, badgeX, 58, badgeW, 38, 8);
    ctx.fillStyle = isDark ? '#0B194B' : '#FFFFFF';
    ctx.fill();
    ctx.lineWidth = 1.5;
    ctx.strokeStyle = isDark ? 'rgba(0, 220, 200, 0.45)' : 'rgba(0, 133, 120, 0.42)';
    ctx.stroke();
    ctx.fillStyle = isDark ? '#00DCC8' : '#008578';
    ctx.textAlign = 'center';
    ctx.fillText(badgeText, badgeX + badgeW / 2, 82);

    // Session Tag / Kicker inside card canvas
    ctx.textAlign = 'left';
    ctx.font = '600 16px "Geist Mono", monospace';
    ctx.fillStyle = isDark ? '#FBBF24' : '#B45309';
    ctx.fillText((inputs.kicker?.value || 'WEEKLY WORKING SESSION · SEASON 7').toUpperCase(), 64, 218);

    // Main Headline Lines
    ctx.font = '700 52px "Cera Pro", "Geist", sans-serif';
    ctx.fillStyle = isDark ? '#FFFFFF' : '#001E64';
    ctx.fillText(inputs.line1?.value || 'Decentralized APIs &', 64, 292);
    ctx.fillText(inputs.line2?.value || 'Builder Governance', 64, 356);

    // Subtitle
    ctx.font = '500 22px "Geist", "Cera Pro", sans-serif';
    ctx.fillStyle = isDark ? '#C7D4EE' : '#334155';
    ctx.fillText(inputs.sub?.value || 'Bring a question, prototype, or proposal. Agenda co-created live.', 64, 424);

    // Date Pill
    const dtText = (inputs.datetime?.value || 'THU 19 NOV · 14:30 UTC').toUpperCase();
    ctx.font = '600 18px "Geist Mono", monospace';
    const pillW = Math.max(300, ctx.measureText(dtText).width + 52);
    roundRect(ctx, 64, 468, pillW, 50, 10);
    ctx.fillStyle = isDark ? '#00DCC8' : '#001E64';
    ctx.fill();
    ctx.fillStyle = isDark ? '#070E2B' : '#FFFFFF';
    ctx.fillText(dtText, 88, 499);

    // Footer Divider & Metadata
    ctx.fillStyle = isDark ? 'rgba(105, 198, 199, 0.24)' : 'rgba(0, 30, 100, 0.14)';
    ctx.fillRect(64, 556, 1072, 1);

    ctx.font = '600 18px "Geist", "Cera Pro", sans-serif';
    ctx.fillStyle = isDark ? '#FFFFFF' : '#0F172A';
    ctx.fillText(inputs.host?.value || 'Facilitated by Newman Lanier & Community Contributors', 64, 606);

    ctx.textAlign = 'right';
    ctx.font = '600 17px "Geist Mono", monospace';
    ctx.fillStyle = isDark ? '#00DCC8' : '#008578';
    ctx.fillText(inputs.url?.value || 'gimbalabs.com/calendar', 1136, 606);
  }

  Object.values(inputs).forEach((el) => {
    if (el) el.addEventListener('input', renderStudioCard);
  });

  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(renderStudioCard);
  }
  renderStudioCard();

  if (exportBtn && canvas) {
    exportBtn.addEventListener('click', () => {
      renderStudioCard();
      const link = document.createElement('a');
      const slug = (inputs.line1?.value || 'open-spaces')
        .toLowerCase()
        .replace(/[^a-z0-9]+/g, '-')
        .replace(/^-|-$/g, '') || 'card';
      link.download = `gimbalabs-${slug}-1200x675.png`;
      link.href = canvas.toDataURL('image/png');
      link.click();
      showToast('Exported 1200×675 PNG card');
    });
  }
})();
