<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <meta name="referrer" content="no-referrer">
  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate, max-age=0">
  <meta http-equiv="Pragma" content="no-cache">
  <meta http-equiv="Expires" content="0">
  <title>Progress Kelas 6</title>

  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      min-height: 100vh;
      display: grid;
      place-items: center;
      padding: 64px 14px 28px;
      background: #f4f7fb;
      color: #172033;
      font-family: system-ui, -apple-system, sans-serif;
    }

    .top-corner {
      position: fixed;
      top: 14px;
      left: 16px;
      z-index: 20;
      display: flex;
      align-items: center;
      gap: 7px;
    }

    .sdia-loader {
      display: flex;
      align-items: center;
      gap: 3px;
    }

    .sdia-box {
      width: 22px;
      height: 22px;
      border-radius: 6px;
      display: grid;
      place-items: center;
      font-weight: 800;
      font-size: 9.5px;
      text-transform: uppercase;
      color: #ffffff;
      background: linear-gradient(145deg, #1d4ed8, #3b82f6 65%, #93c5fd);
      box-shadow: 0 2px 6px rgba(37, 99, 235, 0.2);
      animation: jiggleHalus 2.6s ease-in-out infinite;
    }

    .sdia-box:nth-child(1) { animation-delay: 0s; }
    .sdia-box:nth-child(2) { animation-delay: 0.12s; }
    .sdia-box:nth-child(3) { animation-delay: 0.24s; }
    .sdia-box:nth-child(4) { animation-delay: 0.36s; }

    .redirect-tag {
      font-size: 11px;
      font-weight: 600;
      color: #64748b;
      letter-spacing: 0.2px;
    }

    @keyframes jiggleHalus {
      0%, 100% { transform: translate(0, 0) rotate(0deg); }
      25% { transform: translate(1.5px, -1px) rotate(4deg); }
      50% { transform: translate(0, 0) rotate(0deg); }
      75% { transform: translate(-1.5px, 1px) rotate(-4deg); }
    }

    .card {
      width: 100%;
      max-width: 500px;
      padding: 28px 24px 26px;
      text-align: center;
      background: #ffffff;
      border-radius: 20px;
      box-shadow: 0 12px 40px rgba(23, 32, 51, 0.08);
    }

    .card-header {
      margin-bottom: 20px;
    }

    h1 {
      font-size: 19px;
      line-height: 1.4;
      color: #0f172a;
      margin-bottom: 4px;
    }

    .subtitle {
      font-size: 13px;
      color: #64748b;
    }

    .overall-progress {
      text-align: left;
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 12px;
      padding: 12px 14px;
      margin-bottom: 18px;
    }

    .progress-label {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 12px;
      font-weight: 600;
      color: #334155;
      margin-bottom: 8px;
    }

    .progress-track {
      width: 100%;
      height: 8px;
      background: #e2e8f0;
      border-radius: 999px;
      overflow: hidden;
    }

    .progress-fill {
      height: 100%;
      width: 50%;
      background: linear-gradient(90deg, #1d4ed8, #3b82f6);
      border-radius: 999px;
      transition: width 0.4s ease;
    }

    .rundown-list {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 10px;
      text-align: left;
    }

    .rundown-item a {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding: 13px 14px;
      border-radius: 12px;
      border: 1px solid #e2e8f0;
      background: #ffffff;
      color: #0f172a;
      text-decoration: none;
      transition: all 0.2s ease;
    }

    .rundown-item a:hover {
      border-color: #93c5fd;
      background: #f0f6ff;
      transform: translateY(-1px);
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.08);
    }

    .item-left {
      display: flex;
      align-items: center;
      gap: 12px;
      min-width: 0;
    }

    .step-num {
      flex-shrink: 0;
      width: 26px;
      height: 26px;
      border-radius: 8px;
      display: grid;
      place-items: center;
      font-size: 12px;
      font-weight: 700;
      background: #eff6ff;
      color: #1d4ed8;
    }

    .item-title {
      font-size: 13.5px;
      font-weight: 600;
      color: #1e293b;
      line-height: 1.35;
    }

    .item-right {
      flex-shrink: 0;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .badge {
      font-size: 10.5px;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 999px;
      letter-spacing: 0.2px;
      white-space: nowrap;
    }

    .badge.done {
      background: #dcfce7;
      color: #15803d;
    }

    .badge.progress {
      background: #fef3c7;
      color: #b45309;
    }

    .badge.pending {
      background: #f1f5f9;
      color: #64748b;
    }

    .arrow-icon {
      font-size: 14px;
      color: #94a3b8;
      transition: transform 0.2s ease, color 0.2s ease;
    }

    .rundown-item a:hover .arrow-icon {
      transform: translateX(2px);
      color: #2563eb;
    }

    @media (prefers-reduced-motion: reduce) {
      .sdia-box {
        animation: none;
      }
    }
  </style>
</head>

<body>
  <div class="top-corner">
    <div id="spinner" class="sdia-loader" aria-hidden="true">
      <div class="sdia-box">S</div>
      <div class="sdia-box">D</div>
      <div class="sdia-box">I</div>
      <div class="sdia-box">A</div>
    </div>
    <span class="redirect-tag">redirect link</span>
  </div>

  <main class="card">
    <div class="card-header">
      <h1>Progress</h1>
      <p class="subtitle">Klik masing-masing agenda untuk membuka tautan tujuan</p>
    </div>

    <div class="overall-progress">
      <div class="progress-label">
        <span>Progress Keseluruhan</span>
        <span id="progress-text">2 / 4 Selesai (50%)</span>
      </div>
      <div class="progress-track">
        <div id="progress-fill" class="progress-fill"></div>
      </div>
    </div>

    <ul class="rundown-list">
      <li class="rundown-item" data-status="done">
        <a href="https://ijazah.pendidikan.go.id/konfirmasi-data" target="_blank" rel="noopener noreferrer">
          <div class="item-left">
            <span class="step-num">1</span>
            <span class="item-title">Validasi data Peserta Didik Kelas 6</span>
          </div>
          <div class="item-right">
            <span class="badge done">Selesai</span>
            <span class="arrow-icon">↗</span>
          </div>
        </a>
      </li>

      <li class="rundown-item" data-status="done">
        <a href="https://tka.kemendikdasmen.go.id/tka-2026-sdsmp/" target="_blank" rel="noopener noreferrer">
          <div class="item-left">
            <span class="step-num">2</span>
            <span class="item-title">TKA</span>
          </div>
          <div class="item-right">
            <span class="badge done">Selesai</span>
            <span class="arrow-icon">↗</span>
          </div>
        </a>
      </li>

      <li class="rundown-item" data-status="pending">
        <a href="https://contoh-link-3.com" target="_blank" rel="noopener noreferrer">
          <div class="item-left">
            <span class="step-num">3</span>
            <span class="item-title">Input Nilai Ujian Praktik</span>
          </div>
          <div class="item-right">
            <span class="badge pending">Menunggu</span>
            <span class="arrow-icon">↗</span>
          </div>
        </a>
      </li>

      <li class="rundown-item" data-status="pending">
        <a href="https://contoh-link-4.com" target="_blank" rel="noopener noreferrer">
          <div class="item-left">
            <span class="step-num">4</span>
            <span class="item-title">Input Nilai Ujian Sekolah</span>
          </div>
          <div class="item-right">
            <span class="badge pending">Menunggu</span>
            <span class="arrow-icon">↗</span>
          </div>
        </a>
      </li>
    </ul>
  </main>

  <script>
    // 1. Paksa reload jika browser memuat halaman dari Back-Forward Cache (bfcache)
    window.addEventListener('pageshow', function (event) {
      if (event.persisted) {
        window.location.reload();
      }
    });

    // 2. Hitung progress otomatis
    const items = document.querySelectorAll('.rundown-item');
    const total = items.length;
    const done = document.querySelectorAll('.rundown-item[data-status="done"]').length;
    const percent = total > 0 ? Math.round((done / total) * 100) : 0;

    document.getElementById('progress-text').textContent = `${done} / ${total} Selesai (${percent}%)`;
    document.getElementById('progress-fill').style.width = `${percent}%`;
  </script>
</body>
</html>
