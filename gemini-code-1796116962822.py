html_code = """<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Lifeline — Connecting People. Protecting Lives.</title>
  <style>
    :root {
      --bg: #eef2f6;
      --surface: #ffffff;
      --surface-soft: #f8fafc;
      --primary: #1e3a8a;
      --primary-hover: #172554;
      --text: #0f172a;
      --muted: #475569;
      --border: #cbd5e1;
      --green-bg: #dcfce7;
      --green-text: #166534;
      --amber-bg: #fef3c7;
      --amber-text: #92400e;
      --red: #dc2626;
      --blue: #0284c7;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }

    body {
      background-color: var(--bg);
      color: var(--text);
      line-height: 1.5;
      padding-bottom: 92px;
    }

    .top-header {
      background: var(--surface);
      border-bottom: 1px solid var(--border);
      padding: 14px 5%;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
    }

    .brand-box {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .brand-title {
      font-size: 1.5rem;
      font-weight: 800;
      color: #0f172a;
      line-height: 1.1;
    }

    .brand-sub {
      font-size: 0.72rem;
      letter-spacing: 1.4px;
      color: var(--muted);
      text-transform: uppercase;
      margin-top: 2px;
    }

    .top-controls {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    button {
      cursor: pointer;
      border: none;
      border-radius: 10px;
      padding: 9px 14px;
      font-size: 0.88rem;
      font-weight: 600;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: 0.15s ease;
    }

    button:active {
      transform: scale(0.98);
    }

    .btn-primary {
      background: var(--primary);
      color: #ffffff;
    }

    .btn-primary:hover {
      background: var(--primary-hover);
    }

    .btn-soft {
      background: #e0e7ff;
      color: var(--primary);
    }

    .btn-soft:hover {
      background: #c7d2fe;
    }

    .btn-outline {
      background: var(--surface);
      color: var(--text);
      border: 1px solid var(--border);
    }

    .btn-outline:hover {
      background: var(--surface-soft);
    }

    .btn-danger {
      background: var(--red);
      color: #ffffff;
    }

    .btn-audio {
      background: #e0f2fe;
      color: #0369a1;
      border: 1px solid #bae6fd;
      font-size: 0.82rem;
      padding: 6px 11px;
    }

    .offline-strip {
      background: #dcfce7;
      border-bottom: 1px solid #86efac;
      padding: 8px 5%;
      text-align: center;
      font-size: 0.82rem;
      color: var(--green-text);
      font-weight: 700;
    }

    .sub-bar {
      background: var(--surface);
      border-bottom: 1px solid var(--border);
      padding: 10px 5%;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
    }

    .status-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 0.82rem;
      padding: 4px 10px;
      border-radius: 999px;
      background: #e2e8f0;
      color: var(--text);
      font-weight: 700;
    }

    .pill-north {
      background: #dbeafe;
      color: #1d4ed8;
    }

    .pill-south {
      background: #dcfce7;
      color: #15803d;
    }

    .container {
      max-width: 980px;
      margin: 22px auto;
      padding: 0 5%;
    }

    .page-head {
      display: flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 18px;
    }

    .back-btn {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      background: var(--surface);
      border: 1px solid var(--border);
      color: var(--text);
      justify-content: center;
      font-size: 1.1rem;
    }

    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 18px 20px;
      margin-bottom: 16px;
      box-shadow: 0 2px 6px rgba(15, 23, 42, 0.05);
    }

    .ceasefire-banner {
      background: #fef3c7;
      border: 1px solid #fcd34d;
      border-radius: 16px;
      padding: 18px 20px;
      margin-bottom: 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      cursor: pointer;
    }

    .ceasefire-banner:hover {
      background: #fde68a;
    }

    .ceasefire-eyebrow {
      font-size: 0.72rem;
      font-weight: 800;
      letter-spacing: 1px;
      color: var(--amber-text);
      text-transform: uppercase;
      margin-bottom: 4px;
    }

    .ceasefire-title {
      font-size: 1.15rem;
      font-weight: 800;
      color: #1e293b;
    }

    .ceasefire-sub {
      font-size: 0.9rem;
      color: #78350f;
      margin-top: 2px;
    }

    .hero-title {
      font-size: 1.85rem;
      font-weight: 800;
      color: #0f172a;
      margin-bottom: 4px;
    }

    .hero-sub {
      color: var(--muted);
      font-size: 0.98rem;
      margin-bottom: 20px;
    }

    .action-row {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 18px 20px;
      margin-bottom: 14px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 14px;
      cursor: pointer;
      box-shadow: 0 2px 5px rgba(15, 23, 42, 0.04);
    }

    .action-row:hover {
      border-color: #94a3b8;
      background: #f8fafc;
    }

    .action-left {
      display: flex;
      align-items: center;
      gap: 14px;
    }

    .icon-box {
      width: 48px;
      height: 48px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.35rem;
      flex-shrink: 0;
    }

    .icon-blue { background: #e0e7ff; color: var(--primary); }
    .icon-amber { background: #fef3c7; color: #b45309; }
    .icon-green { background: #dcfce7; color: #15803d; }

    .aid-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 14px;
      margin-top: 12px;
    }

    .aid-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 14px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      box-shadow: 0 2px 5px rgba(15, 23, 42, 0.04);
    }

    .aid-art {
      background: var(--surface-soft);
      padding: 14px;
      text-align: center;
      border-bottom: 1px solid var(--border);
    }

    .aid-art div {
      font-size: 0.72rem;
      font-weight: 800;
      color: var(--primary);
      margin-top: 6px;
    }

    .aid-body {
      padding: 14px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      flex: 1;
      gap: 10px;
    }

    .aid-body h4 {
      font-size: 0.98rem;
      margin-bottom: 4px;
    }

    .aid-body p {
      font-size: 0.85rem;
      color: var(--muted);
    }

    input, select {
      width: 100%;
      padding: 11px 14px;
      border-radius: 10px;
      border: 1px solid #94a3b8;
      background: var(--surface);
      color: var(--text);
      font-size: 0.94rem;
    }

    .form-group {
      margin-bottom: 14px;
    }

    .form-group label {
      display: block;
      font-size: 0.86rem;
      font-weight: 700;
      margin-bottom: 5px;
    }

    .hint-text {
      font-size: 0.78rem;
      color: var(--primary);
      margin-top: 4px;
    }

    .person-item {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px 18px;
      margin-bottom: 12px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      cursor: pointer;
    }

    .person-item:hover {
      background: #f8fafc;
    }

    .avatar {
      width: 42px;
      height: 42px;
      border-radius: 50%;
      background: #e0e7ff;
      color: var(--primary);
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .map-canvas {
      position: relative;
      height: 280px;
      border-radius: 14px;
      border: 1px solid var(--border);
      background: linear-gradient(180deg, #e2ece0 0%, #d7e5d4 100%);
      overflow: hidden;
      margin: 12px 0;
    }

    .map-river {
      position: absolute;
      top: 105px;
      left: -5%;
      width: 110%;
      height: 36px;
      background: #bae6fd;
      transform: rotate(11deg);
    }

    .map-road-1 {
      position: absolute;
      top: 40px;
      left: 0;
      width: 100%;
      height: 16px;
      background: #ffffff;
      transform: rotate(18deg);
    }

    .map-road-2 {
      position: absolute;
      top: 0;
      left: 68%;
      width: 16px;
      height: 100%;
      background: #ffffff;
      transform: rotate(14deg);
    }

    .pin-btn {
      position: absolute;
      width: 34px;
      height: 34px;
      border-radius: 50%;
      padding: 0;
      justify-content: center;
      color: #ffffff;
      font-weight: 800;
      box-shadow: 0 3px 8px rgba(0, 0, 0, 0.2);
    }

    .filter-row {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 16px;
    }

    .filter-chip {
      background: var(--surface);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 7px 14px;
      font-size: 0.85rem;
    }

    .filter-chip.active {
      background: var(--primary);
      color: #ffffff;
      border-color: var(--primary);
    }

    .modal-bg {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.5);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 16px;
      z-index: 120;
    }

    .modal-bg.open {
      display: flex;
    }

    .modal-box {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 18px;
      width: 100%;
      max-width: 450px;
      padding: 22px;
      max-height: 90vh;
      overflow-y: auto;
      box-shadow: 0 14px 34px rgba(15, 23, 42, 0.16);
    }

    .bottom-nav {
      position: fixed;
      bottom: 0;
      left: 0;
      right: 0;
      background: var(--surface);
      border-top: 1px solid var(--border);
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      padding: 8px 3%;
      z-index: 90;
    }

    .nav-tab {
      background: transparent;
      color: var(--muted);
      flex-direction: column;
      gap: 2px;
      padding: 6px;
      border-radius: 12px;
      font-size: 0.78rem;
    }

    .nav-tab.active {
      background: #e0e7ff;
      color: var(--primary);
      font-weight: 700;
    }

    .smol-ad {
      position: fixed;
      right: 12px;
      bottom: 74px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 8px 12px;
      max-width: 245px;
      font-size: 0.74rem;
      display: flex;
      align-items: center;
      gap: 8px;
      z-index: 80;
      box-shadow: 0 4px 14px rgba(15, 23, 42, 0.12);
    }

    .proto-footer {
      margin-top: 20px;
      font-size: 0.8rem;
      color: var(--muted);
    }
  </style>
</head>
<body>

  <header class="top-header">
    <div class="brand-box">
      <img src="GP.png" alt="Lifeline Logo" width="42" height="42" style="border-radius:50%; object-fit:contain;" onload="document.getElementById('svgLogo').style.display='none'" onerror="this.style.display='none'" />
      <svg id="svgLogo" width="42" height="42" viewBox="0 0 44 44" fill="none">
        <path d="M22 4C11.5 4 3.5 12.2 3.5 22.5C3.5 32.8 11.8 40.5 22 40.5C30.8 40.5 38.2 34.4 40.1 26" stroke="#1e293b" stroke-width="2.4" stroke-linecap="round" />
        <circle cx="20.5" cy="16.5" r="5.5" fill="#cbd5e1" />
        <path d="M12.5 32.5C12.5 27.2 16.2 24 20.5 24C24.8 24 28.5 27.2 28.5 32.5" fill="#cbd5e1" />
        <path d="M9 24.5H32L28 33.5H13L9 24.5Z" fill="#f5f5f4" stroke="#e2e8f0" />
        <rect x="28.5" y="7" width="4.2" height="12" rx="1.4" fill="#334155" />
        <rect x="24.6" y="10.9" width="12" height="4.2" rx="1.4" fill="#334155" />
        <path d="M37.5 5.5L38.3 8L40.8 8.8L38.3 9.6L37.5 12.1L36.7 9.6L34.2 8.8L36.7 8L37.5 5.5Z" fill="#0f172a" />
      </svg>
      <div>
        <div class="brand-title">Lifeline</div>
        <div class="brand-sub" data-i18n="tagline">CONNECTING PEOPLE. PROTECTING LIVES.</div>
      </div>
    </div>

    <div class="top-controls">
      <button class="btn-outline" type="button" onclick="stopSpeech()">🔇 <span data-i18n="stopAudio">Tắt tiếng</span></button>
      <button class="btn-outline" type="button" onclick="toggleLang()">🌐 <span id="langLabel">VI / EN</span></button>
      <button class="btn-primary" type="button" id="btnLoginOpen" onclick="openLoginModal()">🔐 <span data-i18n="login">Đăng nhập</span></button>
      <button class="btn-outline" type="button" id="btnLogout" style="display:none;" onclick="logoutUser()"><span data-i18n="logout">Đăng xuất</span></button>
    </div>
  </header>

  <div class="offline-strip" data-i18n="offlineStrip">
    Offline Ready · Syncs at Aid Tents · Simulation
  </div>

  <div class="sub-bar">
    <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
      <span id="rolePill" class="status-pill">Khách (Chưa đăng nhập — Công khai 2 phía)</span>
      <span id="userInfoText" style="font-size:0.82rem; color:var(--muted);"></span>
    </div>
    <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
      <button class="btn-danger" type="button" style="padding:7px 12px; font-size:0.82rem;" onclick="callEmergency('115')">🚑 115</button>
      <button class="btn-danger" type="button" style="padding:7px 12px; font-size:0.82rem;" onclick="callEmergency('114')">🚒 114</button>
      <button class="btn-soft" type="button" onclick="navigate('guide')"><span data-i18n="howToUse">How to use Lifeline</span></button>
    </div>
  </div>

  <main class="container" id="appView"></main>

  <aside class="smol-ad" id="smolAd">
    <div>
      <div style="font-weight:800; color:var(--primary); font-size:0.65rem;">SMOL AD</div>
      <div style="font-weight:700;" data-i18n="adTitle">Đèn pin &amp; pin dự phòng</div>
      <div style="color:var(--muted);" data-i18n="adSub">Hỗ trợ thiết bị khi mất điện.</div>
    </div>
    <button class="btn-outline" type="button" style="padding:3px 7px; font-size:0.72rem;" onclick="document.getElementById('smolAd').style.display='none'">✕</button>
  </aside>

  <nav class="bottom-nav">
    <button class="nav-tab active" id="tab-home" type="button" onclick="navigate('home')">🏠 <span data-i18n="navHome">Home</span></button>
    <button class="nav-tab" id="tab-family" type="button" onclick="navigate('family')">👥 <span data-i18n="navFamily">Family</span></button>
    <button class="nav-tab" id="tab-map" type="button" onclick="navigate('map')">📍 <span data-i18n="navMap">Map</span></button>
    <button class="nav-tab" id="tab-news" type="button" onclick="navigate('news')">📰 <span data-i18n="navNews">News</span></button>
  </nav>

  <div class="modal-bg" id="loginModal">
    <div class="modal-box">
      <h2 style="margin-bottom:4px;" data-i18n="loginTitle">🔐 Đăng nhập &amp; Mã phân vùng</h2>
      <p style="font-size:0.84rem; color:var(--muted); margin-bottom:14px;" data-i18n="loginSub">
        Nhập họ tên thật, ID, mật khẩu cá nhân, mã phía Bắc/Nam và câu hỏi bảo mật tùy chọn.
      </p>
      <form onsubmit="submitLogin(event)">
        <div class="form-group">
          <label data-i18n="lblName">Họ tên thật *</label>
          <input type="text" id="fName" required placeholder="Nguyễn Văn A" />
        </div>
        <div class="form-group">
          <label data-i18n="lblId">ID cá nhân *</label>
          <input type="text" id="fId" required placeholder="ID-01" />
        </div>
        <div class="form-group">
          <label data-i18n="lblPass">Mật khẩu cá nhân *</label>
          <input type="password" id="fPass" required placeholder="••••••" />
        </div>
        <div class="form-group">
          <label data-i18n="lblSide">Mã phân vùng (Phía Bắc / Phía Nam) *</label>
          <input type="text" id="fSide" required placeholder="NORTH2026 hoặc SOUTH2026" />
          <div class="hint-text" data-i18n="sideHint">Mã mẫu: NORTH2026 (Phía Bắc) | SOUTH2026 (Phía Nam)</div>
        </div>
        <div class="form-group">
          <label data-i18n="lblSecQ">Câu hỏi bảo mật cá nhân mỗi lần vào (Tùy chọn)</label>
          <input type="text" id="fSecQ" placeholder="Ví dụ: Món ăn yêu thích của bạn?" />
        </div>
        <div class="form-group">
          <label data-i18n="lblSecA">Đáp án bí mật chỉ mình bạn biết (Tùy chọn)</label>
          <input type="text" id="fSecA" placeholder="Ví dụ: Phở" />
          <div class="hint-text" data-i18n="secHint">Nếu điền, lần sau vào lại cùng ID sẽ hỏi lại câu hỏi này.</div>
        </div>
        <div style="display:flex; justify-content:flex-end; gap:8px; margin-top:14px;">
          <button class="btn-outline" type="button" onclick="closeLoginModal()" data-i18n="cancel">Hủy</button>
          <button class="btn-primary" type="submit" data-i18n="confirm">Xác nhận</button>
        </div>
      </form>
    </div>
  </div>

  <div class="modal-bg" id="infoModal">
    <div class="modal-box" id="infoModalContent"></div>
  </div>

  <script>
    const I18N = {
      vi: {
        tagline: "CONNECTING PEOPLE. PROTECTING LIVES.",
        stopAudio: "Tắt tiếng",
        login: "Đăng nhập",
        logout: "Đăng xuất",
        offlineStrip: "Offline Ready · Syncs at Aid Tents · Simulation",
        howToUse: "How to use Lifeline",
        navHome: "Home",
        navFamily: "Family",
        navMap: "Map",
        navNews: "News",
        guestPill: "Khách (Chưa đăng nhập — Công khai 2 phía)",
        ceaseEyebrow: "DEMO EMERGENCY UPDATE",
        ceaseTitle: "Active Ceasefire Window: 2 Hours Remaining",
        ceaseSub: "Đọc hướng dẫn ngừng bắn và sơ cứu công khai trước khi di chuyển.",
        heroTitle: "You're not alone.",
        heroSub: "Tìm người thân, tránh vùng nguy hiểm, sơ cứu và cập nhật thông tin công khai.",
        famTitle: "Missing Family Finder",
        famSub: "Tìm người thân hoặc chia sẻ vị trí hiện tại (khi đã xác minh phân vùng).",
        mapTitle: "Danger Zone Map",
        mapSub: "Xem cảnh báo nguy hiểm mô phỏng quanh khu vực.",
        newsTitle: "News Report",
        newsSub: "Đọc cập nhật trung lập về ngừng bắn, hàng cứu trợ và tuyến đường an toàn.",
        aidHeading: "🩹 Sơ cứu theo từng vết thương (Công khai cho cả 2 phía)",
        listen: "Nghe đọc",
        loginTitle: "🔐 Đăng nhập & Mã phân vùng",
        loginSub: "Nhập họ tên thật, ID, mật khẩu cá nhân, mã phía Bắc/Nam và câu hỏi bảo mật tùy chọn.",
        lblName: "Họ tên thật *",
        lblId: "ID cá nhân *",
        lblPass: "Mật khẩu cá nhân *",
        lblSide: "Mã phân vùng (Phía Bắc / Phía Nam) *",
        sideHint: "Mã mẫu: NORTH2026 (Phía Bắc) | SOUTH2026 (Phía Nam)",
        lblSecQ: "Câu hỏi bảo mật cá nhân mỗi lần vào (Tùy chọn)",
        lblSecA: "Đáp án bí mật chỉ mình bạn biết (Tùy chọn)",
        secHint: "Nếu điền, lần sau vào lại cùng ID sẽ hỏi lại câu hỏi này.",
        cancel: "Hủy",
        confirm: "Xác nhận",
        adTitle: "Đèn pin & pin dự phòng",
        adSub: "Hỗ trợ thiết bị khi mất điện."
      },
      en: {
        tagline: "CONNECTING PEOPLE. PROTECTING LIVES.",
        stopAudio: "Stop Audio",
        login: "Log In",
        logout: "Log Out",
        offlineStrip: "Offline Ready · Syncs at Aid Tents · Simulation",
        howToUse: "How to use Lifeline",
        navHome: "Home",
        navFamily: "Family",
        navMap: "Map",
        navNews: "News",
        guestPill: "Guest (No Login — Public Both Sides)",
        ceaseEyebrow: "DEMO EMERGENCY UPDATE",
        ceaseTitle: "Active Ceasefire Window: 2 Hours Remaining",
        ceaseSub: "Read the latest instructions before travelling.",
        heroTitle: "You're not alone.",
        heroSub: "Find loved ones, avoid danger, and stay informed.",
        famTitle: "Missing Family Finder",
        famSub: "Search for loved ones or share where you are.",
        mapTitle: "Danger Zone Map",
        mapSub: "See reported hazards around your community.",
        newsTitle: "News Report",
        newsSub: "Read neutral updates about truces and aid.",
        aidHeading: "🩹 First Aid by Injury Type (Public for Both Sides)",
        listen: "Listen",
        loginTitle: "🔐 Secure Login & Side Code",
        loginSub: "Enter real name, ID, personal password, side code, and optional personal question.",
        lblName: "Full Real Name *",
        lblId: "Personal ID *",
        lblPass: "Personal Password *",
        lblSide: "Side Code (North / South) *",
        sideHint: "Demo codes: NORTH2026 (North) | SOUTH2026 (South)",
        lblSecQ: "Personal Security Question Every Join (Optional)",
        lblSecA: "Secret Answer Only You Know (Optional)",
        secHint: "If set, joining again with the same ID will ask this question.",
        cancel: "Cancel",
        confirm: "Confirm",
        adTitle: "Torches & Power Banks",
        adSub: "Keep devices powered offline."
      }
    };

    const AID_ITEMS = [
      {
        badgeVi: "ÉP CHẶT VẢI SẠCH",
        badgeEn: "PRESS FIRMLY",
        titleVi: "Chảy máu / Vết thương hở",
        titleEn: "Bleeding / Open Wounds",
        descVi: "1. Đặt vải sạch lên vết thương. 2. Ấn chặt 2 tay. 3. Nâng cao hơn tim.",
        descEn: "1. Press clean cloth on wound. 2. Hold firm with both hands. 3. Raise above heart.",
        color: "#dc2626",
        bg: "#fee2e2"
      },
      {
        badgeVi: "NƯỚC MÁT SẠCH 20 PHÚT",
        badgeEn: "COOL WATER 20 MIN",
        titleVi: "Bỏng nhiệt / Bỏng nước sôi",
        titleEn: "Burns / Scalds",
        descVi: "1. Xả nước mát sạch (không dùng đá) 20 phút. 2. Tháo đồ chật. 3. Che nhẹ.",
        descEn: "1. Cool water (no ice) for 20 min. 2. Remove tight items. 3. Cover loosely.",
        color: "#0284c7",
        bg: "#e0f2fe"
      },
      {
        badgeVi: "GIỮ NGUYÊN & NẸP",
        badgeEn: "KEEP STILL & SPLINT",
        titleVi: "Gãy xương / Chấn thương chi",
        titleEn: "Fractures / Limb Injury",
        descVi: "1. Không tự nắn thẳng. 2. Dùng nẹp gỗ/đệm cố định tạm thời. 3. Chờ y tế.",
        descEn: "1. Do not straighten limb. 2. Splint with firm support. 3. Wait for medical aid.",
        color: "#d97706",
        bg: "#fef3c7"
      },
      {
        badgeVi: "THÔNG THOÁNG ĐƯỜNG THỞ",
        badgeEn: "CLEAR AIRWAY",
        titleVi: "Khó thở / Ngất xỉu",
        titleEn: "Breathing / Fainting",
        descVi: "1. Nới cổ áo, ra chỗ thoáng. 2. Nằm nghiêng an toàn nếu còn thở. 3. Gọi 115.",
        descEn: "1. Loosen collar & get air. 2. Recovery position if breathing. 3. Call 115.",
        color: "#16a34a",
        bg: "#dcfce7"
      }
    ];

    const FAMILY_RECORDS = [
      { id: 1, name: "Nguyễn Thị Lan", initials: "NT", place: "Camp Hoa Binh · An Hòa", status: "Synced 08:30 · Safe", lookingFor: "Nguyễn Văn Minh", side: "NORTH" },
      { id: 2, name: "Trần Văn Bình", initials: "TV", place: "Quang Tri Aid Tent", status: "Synced 08:15 · Safe", lookingFor: "Trần Thị Hoa", side: "NORTH" },
      { id: 3, name: "Lê Thị Mai", initials: "LT", place: "Hương Thủy Shelter", status: "Synced 09:00 · Safe", lookingFor: "Lê Văn Đức", side: "SOUTH" }
    ];

    const HAZARD_PINS = [
      { id: "bomb", label: "💣", top: "48%", left: "24%", bg: "#dc2626", titleVi: "Unexploded bomb", titleEn: "Unexploded bomb", tipVi: "Giữ khoảng cách ít nhất 200m, không chạm vào vật lạ.", tipEn: "Stay at least 200m back; never touch unknown objects." },
      { id: "water", label: "💧", top: "55%", left: "43%", bg: "#b45309", titleVi: "Toxic water / soil", titleEn: "Toxic water / soil", tipVi: "Không uống hoặc dùng nước/đất nhiễm bẩn gần khu vực.", tipEn: "Do not drink or use contaminated water/soil nearby." },
      { id: "mine", label: "▲", top: "62%", left: "60%", bg: "#ea580c", titleVi: "Landmine", titleEn: "Landmine", tipVi: "Đi đúng đường đã được xác nhận an toàn, không băng qua bãi trống.", tipEn: "Stay on confirmed safe paths; avoid unmarked fields." }
    ];

    const NEWS_ITEMS = [
      {
        tag: "Ceasefires",
        badge: "Ceasefire",
        time: "Today · 09:00",
        title: "Tet Holiday Temporary Truce",
        summary: "Demo travel window: 10:00–12:00. Confirm conditions with a neutral helper before leaving.",
        source: "Neutral aid desk · Fictional bulletin"
      },
      {
        tag: "Aid Supplies",
        badge: "Aid Supplies",
        time: "Today · 08:30",
        title: "Medical & Rice Distribution",
        summary: "Camp Hoa Binh · East aid tent, near the village well. Demo distribution: 09:00–11:00.",
        source: "Neutral aid desk · Fictional bulletin"
      },
      {
        tag: "Safe Routes",
        badge: "Safe Route",
        time: "Today · 08:00",
        title: "Cleared Evacuation Corridor",
        summary: "Demo corridor: Quang Tri shelter to the riverside aid tent. Check with an escort first.",
        source: "Neutral aid desk · Fictional bulletin"
      }
    ];

    let lang = "vi";
    let currentPage = "home";
    let previousPage = "home";
    let activeNewsFilter = "All";
    let selectedHazard = null;
    let offlineSavedBanner = false;

    function tr(key) {
      return I18N[lang][key] || key;
    }

    function getSession() {
      const raw = sessionStorage.getItem("lifeline_session");
      return raw ? JSON.parse(raw) : null;
    }

    function toggleLang() {
      lang = lang === "vi" ? "en" : "vi";
      document.documentElement.lang = lang;
      document.querySelectorAll("[data-i18n]").forEach(el => {
        const k = el.getAttribute("data-i18n");
        if (I18N[lang][k]) el.textContent = I18N[lang][k];
      });
      updateHeaderAuth();
      renderPage();
    }

    function speak(text) {
      if (!("speechSynthesis" in window)) return;
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = lang === "vi" ? "vi-VN" : "en-US";
      window.speechSynthesis.speak(u);
    }

    function stopSpeech() {
      if ("speechSynthesis" in window) window.speechSynthesis.cancel();
    }

    function callEmergency(num) {
      const msg = lang === "vi" ? `Đang gọi khẩn cấp ${num}...` : `Calling emergency ${num}...`;
      speak(msg);
      alert(msg);
    }

    function navigate(page) {
      if (currentPage !== "guide") previousPage = currentPage;
      currentPage = page;
      document.querySelectorAll(".nav-tab").forEach(btn => btn.classList.remove("active"));
      const tab = document.getElementById("tab-" + page);
      if (tab) tab.classList.add("active");
      renderPage();
      window.scrollTo({ top: 0, behavior: "smooth" });
    }

    function openLoginModal() {
      document.getElementById("loginModal").classList.add("open");
    }

    function closeLoginModal() {
      document.getElementById("loginModal").classList.remove("open");
    }

    function submitLogin(e) {
      e.preventDefault();
      const name = document.getElementById("fName").value.trim();
      const id = document.getElementById("fId").value.trim();
      const code = document.getElementById("fSide").value.trim().toUpperCase();
      const secQ = document.getElementById("fSecQ").value.trim();
      const secA = document.getElementById("fSecA").value.trim();

      let side = null;
      if (code === "NORTH2026") side = "NORTH";
      else if (code === "SOUTH2026") side = "SOUTH";
      else {
        alert(lang === "vi" ? "Mã phân vùng phải là NORTH2026 hoặc SOUTH2026." : "Side code must be NORTH2026 or SOUTH2026.");
        return;
      }

      const prevRaw = localStorage.getItem("lifeline_user_" + id);
      const prev = prevRaw ? JSON.parse(prevRaw) : null;

      if (prev && prev.secQ && prev.secA) {
        const reply = prompt((lang === "vi" ? "Câu hỏi bảo mật cá nhân của bạn:\n" : "Your personal security question:\n") + prev.secQ);
        if (!reply || reply.trim().toLowerCase() !== prev.secA.toLowerCase()) {
          alert(lang === "vi" ? "Đáp án bảo mật không đúng!" : "Incorrect security answer!");
          return;
        }
      }

      const profile = {
        name,
        id,
        side,
        secQ: secQ || (prev ? prev.secQ : ""),
        secA: secA || (prev ? prev.secA : "")
      };

      localStorage.setItem("lifeline_user_" + id, JSON.stringify(profile));
      sessionStorage.setItem("lifeline_session", JSON.stringify(profile));
      closeLoginModal();
      updateHeaderAuth();
      renderPage();
    }

    function logoutUser() {
      sessionStorage.removeItem("lifeline_session");
      updateHeaderAuth();
      renderPage();
    }

    function updateHeaderAuth() {
      const user = getSession();
      const pill = document.getElementById("rolePill");
      const info = document.getElementById("userInfoText");
      const loginBtn = document.getElementById("btnLoginOpen");
      const logoutBtn = document.getElementById("btnLogout");

      if (!user) {
        pill.className = "status-pill";
        pill.textContent = tr("guestPill");
        info.textContent = "";
        loginBtn.style.display = "inline-flex";
        logoutBtn.style.display = "none";
      } else {
        pill.className = "status-pill " + (user.side === "NORTH" ? "pill-north" : "pill-south");
        pill.textContent = user.side === "NORTH" ? "NORTH2026 (Phía Bắc)" : "SOUTH2026 (Phía Nam)";
        info.textContent = `${user.name} · ID: ${user.id}${user.secQ ? " · 🛡️" : ""}`;
        loginBtn.style.display = "none";
        logoutBtn.style.display = "inline-flex";
      }
    }

    function openContactModal(person) {
      const modal = document.getElementById("infoModal");
      document.getElementById("infoModalContent").innerHTML = `
        <span style="display:inline-block; background:#e0e7ff; color:var(--primary); font-size:0.7rem; font-weight:800; padding:3px 8px; border-radius:6px; margin-bottom:8px;">FAMILY SUPPORT</span>
        <h2 style="margin-bottom:4px;">Contact Aid Tent</h2>
        <p style="font-size:0.88rem; color:var(--muted); margin-bottom:12px;">${person.name} · ${person.place}</p>
        <ul style="padding-left:18px; font-size:0.9rem; color:var(--text); margin-bottom:16px;">
          <li>Looking for ${person.lookingFor}.</li>
          <li>Ask a local aid volunteer to check this record.</li>
          <li>A demo request will be queued. No real message is sent.</li>
        </ul>
        <button class="btn-primary" type="button" style="width:100%; justify-content:center; margin-bottom:8px;" onclick="alert('Demo request queued at nearest Aid Tent.'); document.getElementById('infoModal').classList.remove('open');">Confirm Contact Request</button>
        <button class="btn-soft" type="button" style="width:100%; justify-content:center;" onclick="document.getElementById('infoModal').classList.remove('open');">Close</button>
      `;
      modal.classList.add("open");
    }

    function openNewsModal(item) {
      const modal = document.getElementById("infoModal");
      document.getElementById("infoModalContent").innerHTML = `
        <span style="display:inline-block; background:#e0e7ff; color:var(--primary); font-size:0.72rem; font-weight:800; padding:3px 8px; border-radius:6px; margin-bottom:8px;">${item.badge}</span>
        <h2 style="margin-bottom:6px;">${item.title}</h2>
        <p style="font-size:0.92rem; color:var(--muted); margin-bottom:10px;">${item.summary}</p>
        <p style="font-size:0.85rem; color:var(--text); margin-bottom:16px;">Simple step: Check with a local aid volunteer and travel only during daylight safe windows. Fictional classroom bulletin.</p>
        <button class="btn-primary" type="button" style="width:100%; justify-content:center;" onclick="document.getElementById('infoModal').classList.remove('open');">Close</button>
      `;
      modal.classList.add("open");
    }

    function renderPage() {
      const view = document.getElementById("appView");
      const user = getSession();

      if (currentPage === "home") {
        const aidCards = AID_ITEMS.map(a => {
          const title = lang === "vi" ? a.titleVi : a.titleEn;
          const desc = lang === "vi" ? a.descVi : a.descEn;
          const badge = lang === "vi" ? a.badgeVi : a.badgeEn;
          return `
            <div class="aid-card">
              <div class="aid-art">
                <svg width="42" height="42" viewBox="0 0 44 44" fill="none">
                  <circle cx="22" cy="22" r="20" fill="${a.bg}" />
                  <path d="M22 10V34M10 22H34" stroke="${a.color}" stroke-width="4" stroke-linecap="round" />
                </svg>
                <div>${badge}</div>
              </div>
              <div class="aid-body">
                <div>
                  <h4>${title}</h4>
                  <p>${desc}</p>
                </div>
                <button class="btn-audio" type="button" onclick="speak('${(title + '. ' + desc).replace(/'/g, "\\'")}')">🔊 ${tr("listen")}</button>
              </div>
            </div>
          `;
        }).join("");

        const sideNotice = user
          ? `<div class="card" style="border-left:4px solid ${user.side === "NORTH" ? "#1d4ed8" : "#15803d"};">
               <strong>${user.side === "NORTH" ? "🛡️ Phía Bắc (NORTH2026)" : "🛡️ Phía Nam (SOUTH2026)"}:</strong>
               <span style="color:var(--muted); font-size:0.9rem;">
                 ${user.side === "NORTH"
                   ? "Điểm tập kết phía Bắc mở cửa 08:00–16:00, có nước sạch."
                   : "Trạm hỗ trợ phía Nam đang hoạt động, ưu tiên đoàn y tế."}
               </span>
             </div>`
          : `<div class="card" style="color:var(--muted); font-size:0.88rem;">
               🔒 ${lang === "vi"
                 ? "Không đăng nhập chỉ hiển thị thông tin công khai chung cho cả 2 phía (không có dữ liệu riêng tư hay cảnh báo mật riêng từng phía)."
                 : "Without login, only public info for both sides is shown (no private data or side-specific restricted alerts)."}
             </div>`;

        view.innerHTML = `
          <div class="ceasefire-banner" onclick="navigate('news')">
            <div>
              <div class="ceasefire-eyebrow">${tr("ceaseEyebrow")}</div>
              <div class="ceasefire-title">${tr("ceaseTitle")}</div>
              <div class="ceasefire-sub">${tr("ceaseSub")}</div>
            </div>
            <span style="font-size:1.3rem; color:#92400e;">›</span>
          </div>

          <h1 class="hero-title">${tr("heroTitle")}</h1>
          <p class="hero-sub">${tr("heroSub")}</p>

          <div class="action-row" onclick="navigate('family')">
            <div class="action-left">
              <div class="icon-box icon-blue">👥</div>
              <div>
                <div style="font-weight:700; font-size:1.05rem;">${tr("famTitle")}</div>
                <div style="color:var(--muted); font-size:0.9rem;">${tr("famSub")}</div>
              </div>
            </div>
            <span style="color:var(--muted); font-size:1.25rem;">›</span>
          </div>

          <div class="action-row" onclick="navigate('map')">
            <div class="action-left">
              <div class="icon-box icon-amber">📍</div>
              <div>
                <div style="font-weight:700; font-size:1.05rem;">${tr("mapTitle")}</div>
                <div style="color:var(--muted); font-size:0.9rem;">${tr("mapSub")}</div>
              </div>
            </div>
            <span style="color:var(--muted); font-size:1.25rem;">›</span>
          </div>

          <div class="action-row" onclick="navigate('news')">
            <div class="action-left">
              <div class="icon-box icon-green">📰</div>
              <div>
                <div style="font-weight:700; font-size:1.05rem;">${tr("newsTitle")}</div>
                <div style="color:var(--muted); font-size:0.9rem;">${tr("newsSub")}</div>
              </div>
            </div>
            <span style="color:var(--muted); font-size:1.25rem;">›</span>
          </div>

          ${sideNotice}

          <div style="margin-top:24px;">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
              <h2 style="font-size:1.15rem; font-weight:800;">${tr("aidHeading")}</h2>
              <button class="btn-audio" type="button" onclick="speak('${tr("aidHeading").replace(/'/g, "\\'")}')">🔊 ${tr("listen")}</button>
            </div>
            <div class="aid-grid">${aidCards}</div>
          </div>
        `;
      } else if (currentPage === "guide") {
        view.innerHTML = `
          <div class="page-head">
            <button class="back-btn" type="button" onclick="navigate(previousPage)">‹</button>
            <div>
              <h1 style="font-size:1.35rem; font-weight:800;">How to use Lifeline</h1>
              <div style="font-size:0.72rem; letter-spacing:1.2px; color:var(--muted);">LIFELINE · CLASSROOM PROTOTYPE</div>
            </div>
          </div>
          <div style="font-size:0.72rem; font-weight:800; letter-spacing:1px; color:var(--primary); margin-bottom:4px;">QUICK START GUIDE</div>
          <h2 style="font-size:1.6rem; font-weight:800; margin-bottom:4px;">A little help, step by step.</h2>
          <p style="color:var(--muted); margin-bottom:16px;">Lifeline imagines how a modern app could help civilians find family, avoid danger, and get aid updates.</p>

          <div class="card" style="background:#fef3c7; border-color:#fcd34d;">
            <div style="font-weight:800; margin-bottom:4px;">Before you begin</div>
            <p style="font-size:0.9rem; color:#78350f;">This is a school demonstration, not a real emergency service. All people, maps, news, and alerts here are fictional examples.</p>
          </div>

          <div class="card">
            <h3 style="margin-bottom:8px;">1. Find or register family</h3>
            <p style="font-size:0.9rem; color:var(--muted);">Tap Family at the bottom, search records, or register your location when verified with a side code.</p>
          </div>

          <div class="card">
            <h3 style="margin-bottom:8px;">2. Explore the danger map</h3>
            <p style="font-size:0.9rem; color:var(--muted);">Tap Map to view simulated hazards and safety tips. Stay away from marked danger zones.</p>
          </div>

          <div class="card">
            <h3 style="margin-bottom:8px;">3. Read news and aid updates</h3>
            <p style="font-size:0.9rem; color:var(--muted);">Tap News to filter All, Ceasefires, Aid Supplies, or Safe Routes.</p>
          </div>

          <div class="card">
            <h3 style="margin-bottom:8px;">4. Move around the app</h3>
            <p style="font-size:0.9rem; color:var(--muted);">Use Home, Family, Map, and News at the bottom to switch sections.</p>
          </div>

          <button class="btn-primary" type="button" style="width:100%; justify-content:center; padding:12px;" onclick="navigate(previousPage)">Back to your previous screen</button>
        `;
      } else if (currentPage === "family") {
        const visibleRecords = user ? FAMILY_RECORDS.filter(r => r.side === user.side) : [];
        view.innerHTML = `
          <div class="page-head">
            <button class="back-btn" type="button" onclick="navigate('home')">‹</button>
            <div>
              <h1 style="font-size:1.35rem; font-weight:800;">Missing Family Finder</h1>
              <div style="font-size:0.72rem; letter-spacing:1.2px; color:var(--muted);">LIFELINE · CLASSROOM PROTOTYPE</div>
            </div>
          </div>

          ${offlineSavedBanner ? `
            <div class="card" style="background:#dcfce7; border-color:#86efac; display:flex; justify-content:space-between; align-items:center;">
              <span style="color:var(--green-text); font-weight:700;">✓ Saved Offline! Will sync at nearest Aid Tent</span>
              <button class="btn-soft" type="button" onclick="offlineSavedBanner=false; renderPage();">Close</button>
            </div>
          ` : ""}

          ${!user ? `
            <div class="card" style="text-align:center; padding:26px;">
              <h3 style="margin-bottom:6px;">🔒 Dữ liệu gia đình được bảo vệ theo phía</h3>
              <p style="color:var(--muted); font-size:0.9rem; margin-bottom:14px;">
                Không đăng nhập chỉ hiển thị thông tin công khai chung cho cả 2 phía. Đăng nhập bằng ID và mã NORTH2026 hoặc SOUTH2026 để tìm/đăng ký hồ sơ theo phía.
              </p>
              <button class="btn-primary" type="button" onclick="openLoginModal()">🔐 Đăng nhập phân vùng</button>
            </div>
          ` : `
            <div class="form-group">
              <label>Search family records</label>
              <input type="text" id="famSearch" placeholder="Name, village, Camp Hoa Binh..." oninput="filterFamilyList()" />
            </div>
            <button class="btn-primary" type="button" style="width:100%; justify-content:center; padding:12px; margin-bottom:18px;" onclick="navigate('register')">+ Register My Location</button>
            <h3 style="margin-bottom:10px;">Family directory <span style="font-weight:400; color:var(--muted); font-size:0.85rem;">· ${user.side}</span></h3>
            <div id="familyList"></div>
          `}
        `;
        if (user) renderFamilyRows(visibleRecords);
      } else if (currentPage === "register") {
        view.innerHTML = `
          <div class="page-head">
            <button class="back-btn" type="button" onclick="navigate('family')">‹</button>
            <div>
              <h1 style="font-size:1.35rem; font-weight:800;">Register Your Location</h1>
              <div style="font-size:0.72rem; letter-spacing:1.2px; color:var(--muted);">LIFELINE · CLASSROOM PROTOTYPE</div>
            </div>
          </div>
          <form class="card" onsubmit="saveOfflineRecord(event)">
            <p style="color:var(--muted); font-size:0.88rem; margin-bottom:14px;">Help your family find you. Use fictional information for this demo.</p>
            <div class="form-group">
              <label>Your Full Name</label>
              <input type="text" id="rName" required placeholder="Đỗ Lê Gia Nhi" />
            </div>
            <div class="form-group">
              <label>Missing Relative's Name</label>
              <input type="text" id="rRel" required placeholder="Đỗ Quang Ninh" />
            </div>
            <div class="form-group">
              <label>Current Aid Camp / Village</label>
              <input type="text" id="rCamp" required placeholder="Camp Hoa Binh" />
            </div>
            <div class="form-group">
              <label>Health Status</label>
              <select id="rHealth">
                <option value="Safe">Safe</option>
                <option value="Needs Medical">Needs Medical</option>
                <option value="Displaced">Displaced</option>
              </select>
            </div>
            <button class="btn-primary" type="submit" style="width:100%; justify-content:center; padding:12px; margin-bottom:8px;">Save Offline Record</button>
            <button class="btn-soft" type="button" style="width:100%; justify-content:center; padding:11px;" onclick="navigate('family')">Cancel</button>
          </form>
        `;
      } else if (currentPage === "map") {
        const pinsHtml = HAZARD_PINS.map(p => `
          <button class="pin-btn" type="button" style="top:${p.top}; left:${p.left}; background:${p.bg};" onclick="selectPin('${p.id}')">${p.label}</button>
        `).join("");

        const detailHtml = selectedHazard ? `
          <div class="card" style="border-left:4px solid var(--red);">
            <h4 style="margin-bottom:4px;">${lang === "vi" ? selectedHazard.titleVi : selectedHazard.titleEn}</h4>
            <p style="font-size:0.9rem; color:var(--muted);">${lang === "vi" ? selectedHazard.tipVi : selectedHazard.tipEn}</p>
          </div>
        ` : "";

        view.innerHTML = `
          <div class="page-head">
            <button class="back-btn" type="button" onclick="navigate('home')">‹</button>
            <div>
              <h1 style="font-size:1.35rem; font-weight:800;">Danger Zone Map</h1>
              <div style="font-size:0.72rem; letter-spacing:1.2px; color:var(--muted);">LIFELINE · CLASSROOM PROTOTYPE</div>
            </div>
          </div>

          <div class="card" style="background:#fef3c7; border-color:#fcd34d;">
            <div style="font-size:0.72rem; font-weight:800; color:var(--amber-text); letter-spacing:0.8px;">SIMULATED PROXIMITY WARNING</div>
            <div style="font-weight:700; margin-top:2px;">ALERT: You are 200m from an Unexploded Bomb zone. Stay back!</div>
          </div>

          <div class="card">
            <div class="map-canvas">
              <div class="map-river"></div>
              <div class="map-road-1"></div>
              <div class="map-road-2"></div>
              <span style="position:absolute; top:12px; left:14px; font-size:0.78rem; font-weight:700; color:#475569;">HƯƠNG THỦY</span>
              <span style="position:absolute; bottom:12px; left:14px; background:#fff; padding:3px 8px; border-radius:6px; font-size:0.68rem; font-weight:700; color:#475569;">MOCK MAP · NOT FOR NAVIGATION</span>
              ${pinsHtml}
            </div>
            <p style="font-size:0.85rem; color:var(--muted);">Tap a warning pin for details and safety instructions.</p>
          </div>

          ${detailHtml}

          <div style="display:flex; gap:14px; flex-wrap:wrap; font-size:0.85rem; color:var(--muted);">
            <span><strong style="color:var(--red);">💣</strong> Unexploded bomb</span>
            <span><strong style="color:#b45309;">💧</strong> Toxic water / soil</span>
            <span><strong style="color:#ea580c;">▲</strong> Landmine</span>
          </div>
        `;
      } else if (currentPage === "news") {
        const filters = ["All", "Ceasefires", "Aid Supplies", "Safe Routes"];
        const chips = filters.map(f => `
          <button class="filter-chip ${activeNewsFilter === f ? "active" : ""}" type="button" onclick="setNewsFilter('${f}')">${f}</button>
        `).join("");

        const list = NEWS_ITEMS.filter(n => activeNewsFilter === "All" || n.tag === activeNewsFilter).map(n => `
          <div class="card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
              <span style="background:#e0e7ff; color:var(--primary); font-size:0.75rem; font-weight:700; padding:3px 10px; border-radius:999px;">${n.badge}</span>
              <span style="font-size:0.82rem; color:var(--muted);">${n.time}</span>
            </div>
            <h3 style="font-size:1.15rem; margin-bottom:4px;">${n.title}</h3>
            <p style="font-size:0.9rem; color:var(--muted); margin-bottom:8px;">${n.summary}</p>
            <div style="font-size:0.82rem; color:var(--green-text); margin-bottom:14px;">✓ ${n.source}</div>
            <button class="btn-soft" type="button" style="width:100%; justify-content:center; padding:11px;" onclick='openNewsModal(${JSON.stringify(n)})'>Read Full Alert ›</button>
          </div>
        `).join("");

        view.innerHTML = `
          <div class="page-head">
            <button class="back-btn" type="button" onclick="navigate('home')">‹</button>
            <div>
              <h1 style="font-size:1.35rem; font-weight:800;">Verified News Report</h1>
              <div style="font-size:0.72rem; letter-spacing:1.2px; color:var(--muted);">LIFELINE · CLASSROOM PROTOTYPE</div>
            </div>
          </div>
          <p style="color:var(--muted); font-size:0.9rem; margin-bottom:12px;">Neutral aid updates · Demo verified, not live reports.</p>
          <div class="filter-row">${chips}</div>
          ${list}
          <div class="proto-footer">
            Inspired by neutral humanitarian work. Not issued by or affiliated with the International Red Cross.
            <div style="text-align:center; margin-top:14px; font-size:0.75rem;">Classroom prototype · Fictional data · Not a real safety tool</div>
          </div>
        `;
      }
    }

    function renderFamilyRows(items) {
      const box = document.getElementById("familyList");
      if (!box) return;
      box.innerHTML = items.map(p => `
        <div class="person-item" onclick='openContactModal(${JSON.stringify(p)})'>
          <div style="display:flex; align-items:center; gap:12px;">
            <div class="avatar">${p.initials}</div>
            <div>
              <div style="font-weight:700;">${p.name}</div>
              <div style="font-size:0.85rem; color:var(--muted);">${p.place}</div>
              <div style="font-size:0.78rem; color:var(--muted);">${p.status}</div>
            </div>
          </div>
          <span style="color:var(--muted); font-size:1.2rem;">›</span>
        </div>
      `).join("");
    }

    function filterFamilyList() {
      const user = getSession();
      if (!user) return;
      const q = document.getElementById("famSearch").value.trim().toLowerCase();
      const filtered = FAMILY_RECORDS.filter(p =>
        p.side === user.side &&
        (p.name.toLowerCase().includes(q) || p.place.toLowerCase().includes(q))
      );
      renderFamilyRows(filtered);
    }

    function saveOfflineRecord(e) {
      e.preventDefault();
      const user = getSession();
      const name = document.getElementById("rName").value.trim();
      const rel = document.getElementById("rRel").value.trim();
      const camp = document.getElementById("rCamp").value.trim();
      const health = document.getElementById("rHealth").value;
      const initials = name.split(" ").slice(0, 2).map(w => w[0] || "").join("").toUpperCase() || "LL";

      FAMILY_RECORDS.unshift({
        id: Date.now(),
        name,
        initials,
        place: camp,
        status: `Saved just now · Pending sync · ${health}`,
        lookingFor: rel,
        side: user ? user.side : "NORTH"
      });
      offlineSavedBanner = true;
      navigate("family");
    }

    function selectPin(id) {
      selectedHazard = HAZARD_PINS.find(p => p.id === id) || null;
      renderPage();
    }

    function setNewsFilter(f) {
      activeNewsFilter = f;
      renderPage();
    }

    updateHeaderAuth();
    renderPage();
  </script>
</body>
</html>
"""

with open("lifeline-v2.html", "w", encoding="utf-8") as f:
    f.write(html_code)

print("Saved lifeline-v2.html successfully.")