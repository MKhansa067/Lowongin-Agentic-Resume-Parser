<!-- Lowongin — Dashboard Ringkasan (Desktop) -->
<!DOCTYPE html><html lang="id"><head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lowongin — Dashboard Ringkasan</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
  <script id="tailwind-config">/** @type {import('tailwindcss').Config} */
globalThis.tailwind = globalThis.tailwind || {};
globalThis.tailwind.config = {
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        'match-tint': '#E6F7F5',
        'match-text': '#005049',
        'gap-tint': '#FFF4E8',
        'gap-text': '#6E3900',
        'light-primary': '#1F108E',
        'light-on-primary': '#FFFFFF',
        'light-primary-container': '#3730A3',
        'light-on-primary-container': '#E2DFFF',
        'light-secondary': '#006A61',
        'light-on-secondary': '#FFFFFF',
        'light-secondary-container': '#B3FFF3',
        'light-on-secondary-container': '#003732',
        'light-tertiary': '#904D00',
        'light-on-tertiary': '#FFFFFF',
        'light-tertiary-container': '#FFEDE3',
        'light-on-tertiary-container': '#4D2600',
        'light-error': '#BA1A1A',
        'light-on-error': '#FFFFFF',
        'light-error-container': '#FFEDEA',
        'light-on-error-container': '#93000A',
        'light-background': '#F8F9FF',
        'light-on-background': '#0B1C30',
        'light-surface': '#F8F9FF',
        'light-surface-dim': '#E5EEFF',
        'light-surface-bright': '#FFFFFF',
        'light-surface-container-lowest': '#FFFFFF',
        'light-surface-container-low': '#F3F6FC',
        'light-surface-container': '#EBF0FA',
        'light-surface-container-high': '#E2E8F5',
        'light-surface-container-highest': '#D3E4FE',
        'light-on-surface': '#0B1C30',
        'light-surface-variant': '#E4E0F1',
        'light-on-surface-variant': '#464553',
        'light-outline': '#777584',
        'light-outline-variant': '#C8C4D5',
        'light-inverse-surface': '#213145',
        'light-inverse-on-surface': '#EAF1FF',
        'light-inverse-primary': '#C3C0FF',
        'light-match': '#006A61',
        'light-on-match': '#FFFFFF',
        'light-match-container': '#B3FFF3',
        'light-on-match-container': '#003732',
        'light-gap': '#904D00',
        'light-on-gap': '#FFFFFF',
        'light-gap-container': '#FFEDE3',
        'light-on-gap-container': '#4D2600',
        'dark-primary': '#C3C0FF',
        'dark-on-primary': '#231691',
        'dark-primary-container': '#3730A3',
        'dark-on-primary-container': '#E2DFFF',
        'dark-secondary': '#6BD8CB',
        'dark-on-secondary': '#003732',
        'dark-secondary-container': '#005049',
        'dark-on-secondary-container': '#B3FFF3',
        'dark-tertiary': '#FFB77D',
        'dark-on-tertiary': '#4D2600',
        'dark-tertiary-container': '#6E3900',
        'dark-on-tertiary-container': '#FFDCC3',
        'dark-error': '#FFB4AB',
        'dark-on-error': '#690005',
        'dark-error-container': '#93000A',
        'dark-on-error-container': '#FFDAD6',
        'dark-background': '#0B1C30',
        'dark-on-background': '#EAF1FF',
        'dark-surface': '#0B1C30',
        'dark-surface-dim': '#0B1C30',
        'dark-surface-bright': '#213145',
        'dark-surface-container-lowest': '#081526',
        'dark-surface-container-low': '#102238',
        'dark-surface-container': '#162A42',
        'dark-surface-container-high': '#1E344F',
        'dark-surface-container-highest': '#28405E',
        'dark-on-surface': '#EAF1FF',
        'dark-surface-variant': '#464553',
        'dark-on-surface-variant': '#C8C4D5',
        'dark-outline': '#918F9E',
        'dark-outline-variant': '#464553',
        'dark-inverse-surface': '#EAF1FF',
        'dark-inverse-on-surface': '#213145',
        'dark-inverse-primary': '#544FC0',
        'dark-match': '#52DBCB',
        'dark-on-match': '#003732',
        'dark-match-container': '#005049',
        'dark-on-match-container': '#B3FFF3',
        'dark-gap': '#FFB77D',
        'dark-on-gap': '#4D2600',
        'dark-gap-container': '#6E3900',
        'dark-on-gap-container': '#FFDCC3',
      },
      borderRadius: {
        'sm': '6px',
        'DEFAULT': '8px',
        'md': '12px',
        'lg': '16px',
        'full': '9999px',
      },
      spacing: {
        'gutter-xs': '4px',
        'gutter-sm': '8px',
        'gutter-md': '16px',
        'gutter-lg': '24px',
        'gutter-xl': '32px',
        'section': '32px',
        'page-margin': '24px',
      },
      fontFamily: {
        'display': ['"Wix Madefor Display"', 'sans-serif'],
        'headline': ['"Wix Madefor Display"', 'sans-serif'],
        'title': ['"Instrument Sans"', 'sans-serif'],
        'body': ['"Instrument Sans"', 'sans-serif'],
        'label': ['"Instrument Sans"', 'sans-serif'],
        'mono': ['"Red Hat Mono"', 'monospace'],
      },
      fontSize: {
        'display-md': ['36px', { lineHeight: '44px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'display-md-mobile': ['28px', { lineHeight: '34px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg': ['28px', { lineHeight: '36px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg-mobile': ['22px', { lineHeight: '28px', letterSpacing: '-0.2px', fontWeight: '700' }],
        'headline-sm': ['20px', { lineHeight: '28px', letterSpacing: '-0.1px', fontWeight: '600' }],
        'title-md': ['16px', { lineHeight: '24px', letterSpacing: '0px', fontWeight: '600' }],
        'body-md': ['15px', { lineHeight: '22px', letterSpacing: '0px', fontWeight: '400' }],
        'body-sm': ['13px', { lineHeight: '20px', letterSpacing: '0px', fontWeight: '400' }],
        'label-lg': ['14px', { lineHeight: '20px', letterSpacing: '0.1px', fontWeight: '600' }],
        'label-sm': ['12px', { lineHeight: '16px', letterSpacing: '0.2px', fontWeight: '500' }],
        'mono-metric': ['32px', { lineHeight: '38px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'mono-sm': ['12px', { lineHeight: '16px', letterSpacing: '0px', fontWeight: '500' }],
      },
      transitionDuration: {
        'state-change': '120ms',
        'surface-enter': '220ms',
        'surface-exit': '150ms',
      },
      transitionDelay: {
        'state-change': '0ms',
        'surface-enter': '0ms',
        'surface-exit': '0ms',
      },
      transitionTimingFunction: {
        'state-change': 'ease-out',
        'surface-enter': 'cubic-bezier(0.2, 0, 0, 1)',
        'surface-exit': 'cubic-bezier(0.3, 0, 1, 1)',
      },
    },
  },
};
if (typeof module !== 'undefined') module.exports = globalThis.tailwind.config;
</script>
  <link href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@600;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Red+Hat+Mono:wght@500;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=block" rel="stylesheet">
  <style>
    .material-symbols-outlined { display: inline-block; width: 1em; height: 1em; line-height: 1 !important; box-sizing: content-box; overflow: hidden; white-space: nowrap; direction: ltr; vertical-align: middle; }
    [hidden] { display: none !important; }
  </style>
</head>
<body class="bg-light-surface text-light-on-surface font-body antialiased">
  <div class="min-h-[1024px] flex flex-col md:flex-row" data-stitch-vh="min-h-[1024px]===min-h-screen">
    <!-- 1. Sidebar Kiri (Streamlit st.sidebar) -->
    <aside class="w-full md:w-64 shrink-0 bg-light-surface-container-low border-b md:border-b-0 md:border-r border-light-outline-variant flex flex-col justify-between p-gutter-lg min-h-[1024px]" data-stitch-vh="min-h-[1024px]===min-h-screen">
      <div class="flex flex-col gap-gutter-xl">
        <!-- Logo Lowongin + Kaca Pembesar -->
        <div class="flex items-center gap-gutter-sm px-gutter-sm">
          <div class="w-9 h-9 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
            <span class="material-symbols-outlined text-headline-sm" aria-hidden="true">search</span>
          </div>
          <div class="flex flex-col">
            <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
            <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">NLP CV Agent</span>
          </div>
        </div>

        <!-- Menu Navigasi -->
        <nav aria-label="Navigasi utama" class="flex flex-col gap-gutter-xs">
          <a href="#" aria-current="page" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded bg-light-primary text-light-on-primary">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">dashboard</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Ringkasan</span>
          </a>
          <a href="../analisis-cv-desktop/AnalisisCVDesktop.html" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container hover:text-light-on-surface transition-colors duration-state-change ease-state-change">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">document_scanner</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Analisis CV</span>
          </a>
          <a href="#bandingkan-role" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container hover:text-light-on-surface transition-colors duration-state-change ease-state-change">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">work_outline</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Jelajahi Role</span>
          </a>
          <a href="#riwayat-sesi" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container hover:text-light-on-surface transition-colors duration-state-change ease-state-change">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">history</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Riwayat</span>
          </a>
        </nav>
      </div>

      <!-- Bagian Bawah: Privasi Data & Profil Pengguna -->
      <div class="flex flex-col gap-gutter-md pt-gutter-lg border-t border-light-outline-variant">
        <div class="p-gutter-md rounded bg-light-surface-container-lowest border border-light-outline-variant flex items-start gap-gutter-sm">
          <span class="material-symbols-outlined text-light-secondary text-title-md shrink-0" aria-hidden="true">verified_user</span>
          <p class="font-body text-body-sm text-light-on-surface-variant text-pretty" data-design-text-token="body-sm">
            Privasi terjaga: teks CV hanya diproses di sesi ini dan tidak disimpan permanen.
          </p>
        </div>

        <div class="flex items-center gap-gutter-md px-gutter-xs">
          <div class="w-9 h-9 rounded-full bg-light-surface-container-highest text-light-primary flex items-center justify-center shrink-0">
            <span class="font-label text-label-lg" data-design-text-token="label-lg">RP</span>
          </div>
          <div class="flex flex-col min-w-0">
            <span class="font-label text-label-lg text-light-on-surface truncate" data-design-text-token="label-lg">Raka Pratama</span>
            <span class="font-body text-body-sm text-light-on-surface-variant truncate" data-design-text-token="body-sm">Mahasiswa Informatika</span>
          </div>
        </div>
      </div>
    </aside>

    <!-- Konten Utama -->
    <main class="flex-1 p-gutter-lg md:p-gutter-xl">
      <div class="max-w-5xl mx-auto flex flex-col gap-section">
        <!-- 2. Header Konten -->
        <header class="flex flex-col md:flex-row md:items-center justify-between gap-gutter-md pb-gutter-lg border-b border-light-outline-variant">
          <div class="flex flex-col gap-gutter-xs max-w-2xl">
            <h1 class="font-headline text-headline-lg text-light-on-surface text-balance" data-design-text-token="headline-lg">
              Halo, siap cari peluang yang cocok?
            </h1>
            <p class="font-body text-body-md text-light-on-surface-variant text-pretty" data-design-text-token="body-md">
              Unggah CV kamu untuk melihat kecocokan skill dengan role target, bukti dari CV, dan rekomendasi belajar yang realistis.
            </p>
          </div>
          <button id="btn-new-analysis" data-component-id="button-with-icon" data-component-type="button" data-component-variant="with-icon" type="button" class="inline-flex items-center justify-center gap-gutter-sm px-gutter-lg py-gutter-sm rounded bg-light-primary text-light-on-primary hover:bg-light-primary-container focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-light-primary transition-colors duration-state-change ease-state-change shrink-0">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">add</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Analisis CV baru</span>
          </button>
        </header>

        <!-- 3. Kartu Unggah CV & 4. Pemilih Target -->
        <section aria-label="Unggah CV dan pilih role target" class="grid grid-cols-1 lg:grid-cols-12 gap-gutter-lg items-stretch">
          <!-- Kartu Unggah CV Besar -->
          <article data-component-id="card-elevated" data-component-type="card" data-component-variant="elevated" class="lg:col-span-7 bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col justify-between gap-gutter-md h-full">
            <div class="flex items-center justify-between gap-gutter-sm">
              <div class="flex items-center gap-gutter-sm">
                <span class="material-symbols-outlined text-light-primary text-headline-sm" aria-hidden="true">description</span>
                <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Unggah CV kamu</h2>
              </div>
              <div class="flex items-center gap-gutter-xs bg-light-surface-container-low p-gutter-xs rounded">
                <button id="mode-file-btn" type="button" class="px-gutter-sm py-gutter-xs rounded-sm bg-light-surface-container-lowest text-light-on-surface font-label text-label-sm shadow-sm">
                  <span data-design-text-token="label-sm">Pilih file</span>
                </button>
                <button id="mode-text-btn" type="button" class="px-gutter-sm py-gutter-xs rounded-sm text-light-on-surface-variant hover:text-light-on-surface font-label text-label-sm">
                  <span data-design-text-token="label-sm">Tempel teks CV</span>
                </button>
              </div>
            </div>

            <!-- Panel Unggah File (st.file_uploader) -->
            <div id="panel-file-upload" class="flex flex-col gap-gutter-md">
              <div class="border border-dashed border-light-outline-variant bg-light-surface-container-low rounded p-gutter-lg flex flex-col items-center text-center gap-gutter-sm">
                <span class="material-symbols-outlined text-light-primary text-headline-lg" aria-hidden="true">upload_file</span>
                <p class="font-body text-body-md text-light-on-surface" data-design-text-token="body-md">
                  Tarik &amp; lepas berkas CV di sini, atau pilih dari perangkatmu
                </p>
                <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
                  Mendukung PDF, JPG, atau PNG · Batas ukuran 5 MB
                </p>
                <button id="btn-pick-file" data-component-id="button-secondary" data-component-type="button" data-component-variant="secondary" type="button" class="mt-gutter-xs inline-flex items-center justify-center gap-gutter-sm px-gutter-md py-gutter-xs rounded bg-light-surface-container-lowest text-light-on-surface border border-light-outline-variant hover:bg-light-surface-container transition-colors duration-state-change ease-state-change">
                  <span class="font-label text-label-lg" data-design-text-token="label-lg">Pilih file</span>
                </button>
              </div>

              <!-- Status File Contoh -->
              <div id="uploaded-file-status" class="flex items-center justify-between gap-gutter-md px-gutter-md py-gutter-sm rounded bg-match-tint text-match-text">
                <div class="flex items-center gap-gutter-sm min-w-0">
                  <span class="material-symbols-outlined text-title-md shrink-0" aria-hidden="true">check_circle</span>
                  <span class="font-mono text-mono-sm truncate" data-design-text-token="mono-sm">CV_Frontend.pdf — Siap dianalisis</span>
                </div>
                <button id="btn-remove-cv" data-component-id="button-icon" data-component-type="button" data-component-variant="icon" type="button" aria-label="Hapus berkas CV" class="inline-flex items-center justify-center w-8 h-8 rounded hover:bg-light-surface-container-lowest text-match-text hover:text-light-error transition-colors duration-state-change ease-state-change shrink-0">
                  <span class="material-symbols-outlined text-title-md" aria-hidden="true">delete</span>
                </button>
              </div>
            </div>

            <!-- Panel Tempel Teks CV (st.text_area) -->
            <div id="panel-text-paste" class="flex flex-col gap-gutter-sm" hidden>
              <label class="flex flex-col gap-gutter-xs">
                <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Tempel isi teks CV kamu</span>
                <textarea rows="5" class="w-full rounded bg-light-surface-container-lowest border border-light-outline-variant p-gutter-md font-body text-body-sm text-light-on-surface focus:border-light-primary focus:ring-1 focus:ring-light-primary" placeholder="Salin pengalaman proyek, organisasi, dan skill dari CV kamu...">Pengalaman Proyek: Membangun landing page responsif menggunakan HTML5 dan CSS Flexbox/Grid. Merancang prototipe UI di Figma dan mengimplementasikan validasi form dengan JavaScript.</textarea>
              </label>
            </div>
          </article>

          <!-- Pemilih Target Role -->
          <article data-component-id="card-elevated" data-component-type="card" data-component-variant="elevated" class="lg:col-span-5 bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col justify-between gap-gutter-md h-full">
            <div class="flex flex-col gap-gutter-md">
              <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Target role &amp; level</h2>

              <!-- Input Pencarian Role -->
              <label data-component-id="input-field-icon" data-component-type="input-field" data-component-variant="with-icon" class="flex flex-col gap-gutter-xs">
                <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Cari role target</span>
                <div class="relative flex items-center">
                  <span class="material-symbols-outlined text-light-on-surface-variant absolute left-3 pointer-events-none" aria-hidden="true">search</span>
                  <input id="input-role-search" type="search" value="Frontend Developer" placeholder="Contoh: Frontend Developer" class="w-full pl-10 pr-gutter-md py-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface font-body text-body-md focus:border-light-primary focus:ring-1 focus:ring-light-primary">
                </div>
              </label>

              <!-- Chip Kategori -->
              <div class="flex flex-col gap-gutter-xs">
                <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">Kategori populer</span>
                <div class="flex flex-wrap items-center gap-gutter-sm">
                  <button type="button" data-role-cat="Frontend Developer" aria-pressed="true" class="role-cat-chip px-gutter-md py-gutter-xs rounded-full bg-light-primary text-light-on-primary font-label text-label-lg transition-colors duration-state-change ease-state-change">
                    <span data-design-text-token="label-lg">Frontend</span>
                  </button>
                  <button type="button" data-role-cat="UI/UX Designer" aria-pressed="false" class="role-cat-chip px-gutter-md py-gutter-xs rounded-full bg-light-surface-container-lowest text-light-on-surface-variant border border-light-outline-variant hover:bg-light-surface-container-low font-label text-label-lg transition-colors duration-state-change ease-state-change">
                    <span data-design-text-token="label-lg">UI/UX</span>
                  </button>
                  <button type="button" data-role-cat="Data Analyst" aria-pressed="false" class="role-cat-chip px-gutter-md py-gutter-xs rounded-full bg-light-surface-container-lowest text-light-on-surface-variant border border-light-outline-variant hover:bg-light-surface-container-low font-label text-label-lg transition-colors duration-state-change ease-state-change">
                    <span data-design-text-token="label-lg">Data</span>
                  </button>
                </div>
              </div>

              <!-- Dropdown Tingkat Pengalaman -->
              <label class="flex flex-col gap-gutter-xs">
                <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Tingkat pengalaman</span>
                <select class="w-full px-gutter-md py-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface font-body text-body-md focus:border-light-primary focus:ring-1 focus:ring-light-primary">
                  <option selected>Mahasiswa / Fresh Graduate</option>
                  <option>Magang (Intern)</option>
                  <option>Junior (1–2 tahun)</option>
                </select>
              </label>
            </div>

            <button id="btn-start-analysis" data-component-id="button-primary" data-component-type="button" data-component-variant="primary" type="button" class="w-full inline-flex items-center justify-center gap-gutter-sm px-gutter-lg py-gutter-sm rounded bg-light-primary text-light-on-primary hover:bg-light-primary-container focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-light-primary transition-colors duration-state-change ease-state-change">
              <span class="material-symbols-outlined text-title-md" aria-hidden="true">play_arrow</span>
              <span class="font-label text-label-lg" data-design-text-token="label-lg">Mulai analisis</span>
            </button>
          </article>
        </section>

        <!-- Progress Banner (Muncul saat tombol Mulai analisis diklik) -->
        <section id="analysis-progress-banner" hidden class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-sm">
          <div class="flex items-center justify-between gap-gutter-md">
            <span id="progress-label" class="font-label text-label-lg text-light-primary" data-design-text-token="label-lg">Membaca CV...</span>
            <span id="progress-pct" class="font-mono text-mono-sm text-light-on-surface-variant tabular-nums" data-design-text-token="mono-sm">35%</span>
          </div>
          <div class="w-full h-2 rounded-full bg-light-surface-container overflow-hidden">
            <div id="progress-bar" class="h-full bg-light-primary rounded-full transition-all duration-surface-enter" style="width: 35%"></div>
          </div>
        </section>

        <!-- State Kosong (Ditampilkan jika user menghapus CV) -->
        <section id="empty-state-section" hidden class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-xl text-center flex flex-col items-center gap-gutter-md shadow-sm">
          <div class="w-12 h-12 rounded-full bg-light-surface-container-low text-light-primary flex items-center justify-center">
            <span class="material-symbols-outlined text-headline-sm" aria-hidden="true">note_add</span>
          </div>
          <div class="flex flex-col gap-gutter-xs max-w-md">
            <h2 class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Belum ada CV yang dianalisis</h2>
            <p class="font-body text-body-md text-light-on-surface-variant text-pretty" data-design-text-token="body-md">
              Unggah CV PDF/gambar atau tempel teks pengalamanmu untuk melihat skor kecocokan dan skill yang perlu diprioritaskan.
            </p>
          </div>
          <button id="btn-restore-sample" type="button" class="inline-flex items-center gap-gutter-sm px-gutter-lg py-gutter-sm rounded bg-light-primary text-light-on-primary hover:bg-light-primary-container">
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Muat contoh CV_Frontend.pdf</span>
          </button>
        </section>

        <!-- Kontainer Hasil Analisis -->
        <div id="results-container" class="flex flex-col gap-section">
          <!-- 5. Area Hasil Analisis Contoh (Metric + Progress Bar ala Streamlit) -->
          <section aria-label="Skor kecocokan CV" class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col md:flex-row items-stretch md:items-center gap-gutter-xl">
            <!-- Metrik & Progress Bar Native -->
            <div class="w-full md:w-64 shrink-0 flex flex-col gap-gutter-sm p-gutter-md rounded-md bg-light-surface-container-low border border-light-outline-variant">
              <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">Skor kecocokan</span>
              <div class="flex items-baseline justify-between gap-gutter-sm">
                <span id="score-number" class="font-mono text-mono-metric text-light-on-surface tabular-nums" data-design-text-token="mono-metric">78%</span>
                <span id="score-badge" class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm" data-design-text-token="label-sm">Cukup cocok</span>
              </div>
              <div class="w-full h-2.5 rounded-full bg-light-surface-container overflow-hidden" role="progressbar" aria-valuenow="78" aria-valuemin="0" aria-valuemax="100" aria-label="Persentase kecocokan CV">
                <div class="h-full bg-light-secondary rounded-full" style="width: 78%"></div>
              </div>
              <span class="font-mono text-mono-sm text-light-on-surface-variant truncate" data-design-text-token="mono-sm">CV_Frontend.pdf</span>
            </div>

            <div class="flex-1 flex flex-col gap-gutter-sm">
              <div class="flex flex-wrap items-center gap-gutter-sm">
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm" data-design-text-token="label-sm">Cukup cocok</span>
                <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Role target:</span>
                <span id="active-role-label" class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Frontend Developer</span>
              </div>
              <p class="font-body text-body-md text-light-on-surface-variant text-pretty" data-design-text-token="body-md">
                Fondasi web dasar dan desain antarmuka kamu sudah kuat untuk level mahasiswa. Menambahkan pengalaman React dan pengujian dasar akan langsung meningkatkan kesiapanmu.
              </p>
              <div class="flex flex-wrap items-center gap-gutter-md pt-gutter-xs text-light-on-surface-variant">
                <span class="font-body text-body-sm tabular-nums" data-design-text-token="body-sm">4 skill cocok terdeteksi</span>
                <span aria-hidden="true">·</span>
                <span class="font-body text-body-sm tabular-nums" data-design-text-token="body-sm">3 skill perlu dikembangkan</span>
              </div>
            </div>
          </section>

          <!-- 6. Dua Kartu Berdampingan: Skill Cocok vs Perlu Dikembangkan -->
          <section aria-label="Rincian kecocokan skill" class="flex flex-col gap-gutter-sm">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-gutter-lg items-stretch">
              <!-- Skill yang cocok -->
              <article data-component-id="card-elevated" data-component-type="card" data-component-variant="elevated" class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-md h-full">
                <header class="flex items-center justify-between gap-gutter-sm">
                  <div class="flex items-center gap-gutter-sm">
                    <span class="material-symbols-outlined text-light-secondary text-title-md" aria-hidden="true">check_circle</span>
                    <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Skill yang cocok</h2>
                  </div>
                  <span class="font-mono text-mono-sm text-match-text bg-match-tint px-gutter-sm py-gutter-xs rounded-full tabular-nums" data-design-text-token="mono-sm">4 skill</span>
                </header>
                <div id="matched-skills-list" class="flex flex-wrap gap-gutter-sm">
                  <span data-component-id="chip-match" data-component-type="chip" data-component-variant="with-icon" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text">
                    <span class="material-symbols-outlined text-body-sm" aria-hidden="true">check</span>
                    <span class="font-label text-label-lg" data-design-text-token="label-lg">HTML</span>
                  </span>
                  <span data-component-id="chip-match" data-component-type="chip" data-component-variant="with-icon" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text">
                    <span class="material-symbols-outlined text-body-sm" aria-hidden="true">check</span>
                    <span class="font-label text-label-lg" data-design-text-token="label-lg">CSS</span>
                  </span>
                  <span data-component-id="chip-match" data-component-type="chip" data-component-variant="with-icon" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text">
                    <span class="material-symbols-outlined text-body-sm" aria-hidden="true">check</span>
                    <span class="font-label text-label-lg" data-design-text-token="label-lg">JavaScript</span>
                  </span>
                  <span data-component-id="chip-match" data-component-type="chip" data-component-variant="with-icon" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text">
                    <span class="material-symbols-outlined text-body-sm" aria-hidden="true">check</span>
                    <span class="font-label text-label-lg" data-design-text-token="label-lg">Figma</span>
                  </span>
                </div>
              </article>

              <!-- Skill yang perlu dikembangkan -->
              <article data-component-id="card-elevated" data-component-type="card" data-component-variant="elevated" class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-md h-full">
                <header class="flex items-center justify-between gap-gutter-sm">
                  <div class="flex items-center gap-gutter-sm">
                    <span class="material-symbols-outlined text-light-tertiary text-title-md" aria-hidden="true">trending_up</span>
                    <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Skill yang perlu dikembangkan</h2>
                  </div>
                  <span class="font-mono text-mono-sm text-gap-text bg-gap-tint px-gutter-sm py-gutter-xs rounded-full tabular-nums" data-design-text-token="mono-sm">3 skill</span>
                </header>
                <div id="gap-skills-list" class="flex flex-wrap gap-gutter-sm">
                  <span data-component-id="chip-gap" data-component-type="chip" data-component-variant="with-icon" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-xs rounded-full bg-gap-tint text-gap-text">
                    <span class="material-symbols-outlined text-body-sm" aria-hidden="true">arrow_upward</span>
                    <span class="font-label text-label-lg" data-design-text-token="label-lg">React</span>
                  </span>
                  <span data-component-id="chip-gap" data-component-type="chip" data-component-variant="with-icon" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-xs rounded-full bg-gap-tint text-gap-text">
                    <span class="material-symbols-outlined text-body-sm" aria-hidden="true">arrow_upward</span>
                    <span class="font-label text-label-lg" data-design-text-token="label-lg">Testing</span>
                  </span>
                  <span data-component-id="chip-gap" data-component-type="chip" data-component-variant="with-icon" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-xs rounded-full bg-gap-tint text-gap-text">
                    <span class="material-symbols-outlined text-body-sm" aria-hidden="true">arrow_upward</span>
                    <span class="font-label text-label-lg" data-design-text-token="label-lg">Accessibility</span>
                  </span>
                </div>
              </article>
            </div>
            <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
              Catatan: Hasil ini membantu kamu memetakan kesiapan belajar, bukan keputusan perekrutan dari perusahaan.
            </p>
          </section>

          <!-- 7. Kenapa hasil ini? & 8. Langkah berikutnya -->
          <section class="grid grid-cols-1 lg:grid-cols-12 gap-gutter-lg items-stretch">
            <!-- Kenapa hasil ini? (st.expander style) -->
            <article class="lg:col-span-7 bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-md h-full">
              <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Kenapa hasil ini?</h2>
              <div class="flex flex-col gap-gutter-sm">
                <details open class="rounded border border-light-outline-variant bg-light-surface-container-low p-gutter-md">
                  <summary class="font-label text-label-lg text-light-on-surface cursor-pointer flex items-center justify-between gap-gutter-sm">
                    <span>CSS disebut dalam proyek landing page</span>
                    <span class="material-symbols-outlined text-light-secondary text-title-md" aria-hidden="true">expand_more</span>
                  </summary>
                  <p class="mt-gutter-sm font-body text-body-sm text-light-on-surface-variant text-pretty" data-design-text-token="body-sm">
                    Bukti CV: “Membangun landing page responsif menggunakan HTML5 dan CSS Flexbox/Grid untuk acara kampus.”
                  </p>
                </details>

                <details class="rounded border border-light-outline-variant bg-light-surface-container-low p-gutter-md">
                  <summary class="font-label text-label-lg text-light-on-surface cursor-pointer flex items-center justify-between gap-gutter-sm">
                    <span>JavaScript &amp; Figma ditemukan di pengalaman kepanitiaan</span>
                    <span class="material-symbols-outlined text-light-secondary text-title-md" aria-hidden="true">expand_more</span>
                  </summary>
                  <p class="mt-gutter-sm font-body text-body-sm text-light-on-surface-variant text-pretty" data-design-text-token="body-sm">
                    Bukti CV: “Merancang prototipe Figma dan menambahkan validasi form pendaftaran dengan JavaScript.”
                  </p>
                </details>

                <details class="rounded border border-light-outline-variant bg-light-surface-container-low p-gutter-md">
                  <summary class="font-label text-label-lg text-light-on-surface cursor-pointer flex items-center justify-between gap-gutter-sm">
                    <span>Pengalaman React belum ditemukan</span>
                    <span class="material-symbols-outlined text-light-tertiary text-title-md" aria-hidden="true">expand_more</span>
                  </summary>
                  <p class="mt-gutter-sm font-body text-body-sm text-light-on-surface-variant text-pretty" data-design-text-token="body-sm">
                    Belum ada penyebutan library React, pengujian komponen (Testing), atau praktik Accessibility pada teks CV.
                  </p>
                </details>
              </div>
            </article>

            <!-- Langkah berikutnya -->
            <article data-component-id="card-action" data-component-type="card" data-component-variant="action" class="lg:col-span-5 bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col justify-between gap-gutter-md h-full">
              <div class="flex flex-col gap-gutter-md">
                <header>
                  <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Langkah berikutnya</h2>
                  <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Prioritas belajar yang paling berdampak</p>
                </header>
                <ol class="flex flex-col gap-gutter-sm list-decimal list-inside font-body text-body-md text-light-on-surface">
                  <li>Pelajari dasar komponen &amp; state di React lewat satu mini-proyek.</li>
                  <li>Tambahkan 2–3 unit test sederhana agar kode lebih terpercaya.</li>
                  <li>Periksa label form dan kontras warna untuk aksesibilitas dasar.</li>
                </ol>
              </div>
              <footer class="pt-gutter-sm flex flex-col gap-gutter-sm">
                <button id="btn-roadmap" type="button" class="w-full inline-flex items-center justify-center gap-gutter-sm px-gutter-md py-gutter-sm rounded bg-light-surface-container-low text-light-primary border border-light-outline-variant hover:bg-light-surface-container font-label text-label-lg transition-colors duration-state-change ease-state-change">
                  <span class="material-symbols-outlined text-title-md" aria-hidden="true">map</span>
                  <span data-design-text-token="label-lg">Lihat roadmap skill</span>
                </button>
                <div id="roadmap-drawer" hidden class="p-gutter-md rounded bg-light-surface-container-low border border-light-outline-variant font-body text-body-sm text-light-on-surface-variant">
                  Minggu 1: React Dasar · Minggu 2: Testing Komponen · Minggu 3: Audit Aksesibilitas.
                </div>
              </footer>
            </article>
          </section>

          <!-- Bandingkan Beberapa Role dari Skor Tertinggi (st.dataframe sederhana) -->
          <section id="bandingkan-role" class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-md">
            <div class="flex flex-wrap items-center justify-between gap-gutter-sm">
              <div class="flex flex-col gap-gutter-xs">
                <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Bandingkan kecocokan dengan role lain</h2>
                <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Diurutkan dari skor kecocokan tertinggi berdasarkan CV yang sama</p>
              </div>
            </div>
            <div class="overflow-x-auto">
              <table class="w-full text-left border-collapse">
                <thead>
                  <tr class="border-b border-light-outline-variant text-light-on-surface-variant font-label text-label-sm">
                    <th class="py-gutter-sm pr-gutter-md">Role Target</th>
                    <th class="py-gutter-sm pr-gutter-md">Skor</th>
                    <th class="py-gutter-sm pr-gutter-md">Skill Cocok Utama</th>
                    <th class="py-gutter-sm">Gap Utama</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-light-outline-variant font-body text-body-sm">
                  <tr>
                    <td class="py-gutter-md pr-gutter-md font-label text-label-lg text-light-on-surface">Frontend Developer</td>
                    <td class="py-gutter-md pr-gutter-md font-mono text-mono-sm text-match-text tabular-nums">78%</td>
                    <td class="py-gutter-md pr-gutter-md text-light-on-surface-variant">HTML, CSS, JavaScript, Figma</td>
                    <td class="py-gutter-md text-gap-text">React, Testing, Accessibility</td>
                  </tr>
                  <tr>
                    <td class="py-gutter-md pr-gutter-md font-label text-label-lg text-light-on-surface">UI/UX Designer</td>
                    <td class="py-gutter-md pr-gutter-md font-mono text-mono-sm text-match-text tabular-nums">71%</td>
                    <td class="py-gutter-md pr-gutter-md text-light-on-surface-variant">Figma, HTML, CSS</td>
                    <td class="py-gutter-md text-gap-text">User Research, Usability Testing</td>
                  </tr>
                  <tr>
                    <td class="py-gutter-md pr-gutter-md font-label text-label-lg text-light-on-surface">Data Analyst</td>
                    <td class="py-gutter-md pr-gutter-md font-mono text-mono-sm text-light-on-surface-variant tabular-nums">42%</td>
                    <td class="py-gutter-md pr-gutter-md text-light-on-surface-variant">Dokumentasi Dasar</td>
                    <td class="py-gutter-md text-gap-text">SQL, Python Pandas, Visualisasi Data</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>
        </div>

        <!-- 9. Cara Kerja Lowongin & Keterangan OCR -->
        <section aria-label="Cara kerja Lowongin" class="bg-light-surface-container-low border border-light-outline-variant rounded-md p-gutter-lg flex flex-col gap-gutter-md">
          <div class="flex items-center gap-gutter-sm">
            <span class="material-symbols-outlined text-light-primary text-title-md" aria-hidden="true">psychology</span>
            <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Cara kerja Lowongin</h2>
          </div>
          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-gutter-md">
            <div class="p-gutter-md rounded bg-light-surface-container-lowest border border-light-outline-variant">
              <span class="font-label text-label-lg text-light-primary" data-design-text-token="label-lg">1. Ekstrak teks CV</span>
              <p class="mt-gutter-xs font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Membaca teks PDF secara langsung atau memakai OCR bila CV berupa gambar.</p>
            </div>
            <div class="p-gutter-md rounded bg-light-surface-container-lowest border border-light-outline-variant">
              <span class="font-label text-label-lg text-light-primary" data-design-text-token="label-lg">2. Pahami skill</span>
              <p class="mt-gutter-xs font-body text-body-sm text-light-on-surface-variant text-balance" data-design-text-token="body-sm">Mengenali skill teknis dan konteks proyek yang tertulis di CV.</p>
            </div>
            <div class="p-gutter-md rounded bg-light-surface-container-lowest border border-light-outline-variant">
              <span class="font-label text-label-lg text-light-primary" data-design-text-token="label-lg">3. Bandingkan role</span>
              <p class="mt-gutter-xs font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Mencocokkan daftar skill dengan kebutuhan role yang dipilih.</p>
            </div>
            <div class="p-gutter-md rounded bg-light-surface-container-lowest border border-light-outline-variant">
              <span class="font-label text-label-lg text-light-primary" data-design-text-token="label-lg">4. Jelaskan gap</span>
              <p class="mt-gutter-xs font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Menyajikan alasan berbasis bukti CV dan saran belajar berikutnya.</p>
            </div>
          </div>
          <div data-component-id="alert-info" data-component-type="alert" data-component-variant="info" class="flex items-start gap-gutter-sm text-light-on-surface-variant">
            <span class="material-symbols-outlined text-light-primary text-title-md shrink-0" aria-hidden="true">info</span>
            <p class="font-body text-body-sm" data-design-text-token="body-sm">
              OCR hanya dipakai untuk CV berformat gambar atau hasil scan. Skor kecocokan bersifat panduan persiapan diri, bukan jaminan diterima kerja.
            </p>
          </div>
        </section>
      </div>
    </main>
  </div>

  <script>
    (function () {
      const modeFileBtn = document.getElementById('mode-file-btn');
      const modeTextBtn = document.getElementById('mode-text-btn');
      const panelFile = document.getElementById('panel-file-upload');
      const panelText = document.getElementById('panel-text-paste');
      const btnRemove = document.getElementById('btn-remove-cv');
      const btnRestore = document.getElementById('btn-restore-sample');
      const fileStatus = document.getElementById('uploaded-file-status');
      const emptySection = document.getElementById('empty-state-section');
      const resultsContainer = document.getElementById('results-container');
      const btnStart = document.getElementById('btn-start-analysis');
      const progressBanner = document.getElementById('analysis-progress-banner');
      const progressLabel = document.getElementById('progress-label');
      const progressPct = document.getElementById('progress-pct');
      const progressBar = document.getElementById('progress-bar');
      const btnRoadmap = document.getElementById('btn-roadmap');
      const roadmapDrawer = document.getElementById('roadmap-drawer');
      const roleSearch = document.getElementById('input-role-search');
      const activeRoleLabel = document.getElementById('active-role-label');
      const catChips = document.querySelectorAll('.role-cat-chip');

      modeFileBtn.addEventListener('click', function () {
        panelFile.hidden = false;
        panelText.hidden = true;
        modeFileBtn.classList.add('bg-light-surface-container-lowest', 'text-light-on-surface', 'shadow-sm');
        modeTextBtn.classList.remove('bg-light-surface-container-lowest', 'text-light-on-surface', 'shadow-sm');
      });

      modeTextBtn.addEventListener('click', function () {
        panelFile.hidden = true;
        panelText.hidden = false;
        modeTextBtn.classList.add('bg-light-surface-container-lowest', 'text-light-on-surface', 'shadow-sm');
        modeFileBtn.classList.remove('bg-light-surface-container-lowest', 'text-light-on-surface', 'shadow-sm');
      });

      btnRemove.addEventListener('click', function () {
        fileStatus.hidden = true;
        resultsContainer.hidden = true;
        emptySection.hidden = false;
      });

      btnRestore.addEventListener('click', function () {
        fileStatus.hidden = false;
        emptySection.hidden = true;
        resultsContainer.hidden = false;
      });

      btnRoadmap.addEventListener('click', function () {
        roadmapDrawer.hidden = !roadmapDrawer.hidden;
      });

      catChips.forEach(function (chip) {
        chip.addEventListener('click', function () {
          catChips.forEach(function (c) {
            c.setAttribute('aria-pressed', 'false');
            c.classList.remove('bg-light-primary', 'text-light-on-primary');
            c.classList.add('bg-light-surface-container-lowest', 'text-light-on-surface-variant', 'border', 'border-light-outline-variant');
          });
          chip.setAttribute('aria-pressed', 'true');
          chip.classList.add('bg-light-primary', 'text-light-on-primary');
          chip.classList.remove('bg-light-surface-container-lowest', 'text-light-on-surface-variant', 'border', 'border-light-outline-variant');
          const role = chip.getAttribute('data-role-cat');
          roleSearch.value = role;
          activeRoleLabel.textContent = role;
        });
      });

      btnStart.addEventListener('click', function () {
        progressBanner.hidden = false;
        const steps = [
          { text: 'Membaca CV...', pct: '35%', w: '35%' },
          { text: 'Mengekstrak skill...', pct: '70%', w: '70%' },
          { text: 'Mencocokkan role...', pct: '100%', w: '100%' }
        ];
        let idx = 0;
        const timer = setInterval(function () {
          if (idx >= steps.length) {
            clearInterval(timer);
            setTimeout(function () {
              progressBanner.hidden = true;
              emptySection.hidden = true;
              resultsContainer.hidden = false;
            }, 350);
            return;
          }
          progressLabel.textContent = steps[idx].text;
          progressPct.textContent = steps[idx].pct;
          progressBar.style.width = steps[idx].w;
          idx += 1;
        }, 500);
      });
    })();
  </script>


</body></html>

<!-- Lowongin — Analisis CV 3 Langkah (Desktop) -->
<!DOCTYPE html><html lang="id"><head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lowongin — Analisis CV 3 Langkah</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
  <script id="tailwind-config">/** @type {import('tailwindcss').Config} */
globalThis.tailwind = globalThis.tailwind || {};
globalThis.tailwind.config = {
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        'match-tint': '#E6F7F5',
        'match-text': '#005049',
        'gap-tint': '#FFF4E8',
        'gap-text': '#6E3900',
        'light-primary': '#1F108E',
        'light-on-primary': '#FFFFFF',
        'light-primary-container': '#3730A3',
        'light-on-primary-container': '#E2DFFF',
        'light-secondary': '#006A61',
        'light-on-secondary': '#FFFFFF',
        'light-secondary-container': '#B3FFF3',
        'light-on-secondary-container': '#003732',
        'light-tertiary': '#904D00',
        'light-on-tertiary': '#FFFFFF',
        'light-tertiary-container': '#FFEDE3',
        'light-on-tertiary-container': '#4D2600',
        'light-error': '#BA1A1A',
        'light-on-error': '#FFFFFF',
        'light-error-container': '#FFEDEA',
        'light-on-error-container': '#93000A',
        'light-background': '#F8F9FF',
        'light-on-background': '#0B1C30',
        'light-surface': '#F8F9FF',
        'light-surface-dim': '#E5EEFF',
        'light-surface-bright': '#FFFFFF',
        'light-surface-container-lowest': '#FFFFFF',
        'light-surface-container-low': '#F3F6FC',
        'light-surface-container': '#EBF0FA',
        'light-surface-container-high': '#E2E8F5',
        'light-surface-container-highest': '#D3E4FE',
        'light-on-surface': '#0B1C30',
        'light-surface-variant': '#E4E0F1',
        'light-on-surface-variant': '#464553',
        'light-outline': '#777584',
        'light-outline-variant': '#C8C4D5',
        'light-inverse-surface': '#213145',
        'light-inverse-on-surface': '#EAF1FF',
        'light-inverse-primary': '#C3C0FF',
        'light-match': '#006A61',
        'light-on-match': '#FFFFFF',
        'light-match-container': '#B3FFF3',
        'light-on-match-container': '#003732',
        'light-gap': '#904D00',
        'light-on-gap': '#FFFFFF',
        'light-gap-container': '#FFEDE3',
        'light-on-gap-container': '#4D2600',
        'dark-primary': '#C3C0FF',
        'dark-on-primary': '#231691',
        'dark-primary-container': '#3730A3',
        'dark-on-primary-container': '#E2DFFF',
        'dark-secondary': '#6BD8CB',
        'dark-on-secondary': '#003732',
        'dark-secondary-container': '#005049',
        'dark-on-secondary-container': '#B3FFF3',
        'dark-tertiary': '#FFB77D',
        'dark-on-tertiary': '#4D2600',
        'dark-tertiary-container': '#6E3900',
        'dark-on-tertiary-container': '#FFDCC3',
        'dark-error': '#FFB4AB',
        'dark-on-error': '#690005',
        'dark-error-container': '#93000A',
        'dark-on-error-container': '#FFDAD6',
        'dark-background': '#0B1C30',
        'dark-on-background': '#EAF1FF',
        'dark-surface': '#0B1C30',
        'dark-surface-dim': '#0B1C30',
        'dark-surface-bright': '#213145',
        'dark-surface-container-lowest': '#081526',
        'dark-surface-container-low': '#102238',
        'dark-surface-container': '#162A42',
        'dark-surface-container-high': '#1E344F',
        'dark-surface-container-highest': '#28405E',
        'dark-on-surface': '#EAF1FF',
        'dark-surface-variant': '#464553',
        'dark-on-surface-variant': '#C8C4D5',
        'dark-outline': '#918F9E',
        'dark-outline-variant': '#464553',
        'dark-inverse-surface': '#EAF1FF',
        'dark-inverse-on-surface': '#213145',
        'dark-inverse-primary': '#544FC0',
        'dark-match': '#52DBCB',
        'dark-on-match': '#003732',
        'dark-match-container': '#005049',
        'dark-on-match-container': '#B3FFF3',
        'dark-gap': '#FFB77D',
        'dark-on-gap': '#4D2600',
        'dark-gap-container': '#6E3900',
        'dark-on-gap-container': '#FFDCC3',
      },
      borderRadius: {
        'sm': '6px',
        'DEFAULT': '8px',
        'md': '12px',
        'lg': '16px',
        'full': '9999px',
      },
      spacing: {
        'gutter-xs': '4px',
        'gutter-sm': '8px',
        'gutter-md': '16px',
        'gutter-lg': '24px',
        'gutter-xl': '32px',
        'section': '32px',
        'page-margin': '24px',
      },
      fontFamily: {
        'display': ['"Wix Madefor Display"', 'sans-serif'],
        'headline': ['"Wix Madefor Display"', 'sans-serif'],
        'title': ['"Instrument Sans"', 'sans-serif'],
        'body': ['"Instrument Sans"', 'sans-serif'],
        'label': ['"Instrument Sans"', 'sans-serif'],
        'mono': ['"Red Hat Mono"', 'monospace'],
      },
      fontSize: {
        'display-md': ['36px', { lineHeight: '44px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'display-md-mobile': ['28px', { lineHeight: '34px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg': ['28px', { lineHeight: '36px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg-mobile': ['22px', { lineHeight: '28px', letterSpacing: '-0.2px', fontWeight: '700' }],
        'headline-sm': ['20px', { lineHeight: '28px', letterSpacing: '-0.1px', fontWeight: '600' }],
        'title-md': ['16px', { lineHeight: '24px', letterSpacing: '0px', fontWeight: '600' }],
        'body-md': ['15px', { lineHeight: '22px', letterSpacing: '0px', fontWeight: '400' }],
        'body-sm': ['13px', { lineHeight: '20px', letterSpacing: '0px', fontWeight: '400' }],
        'label-lg': ['14px', { lineHeight: '20px', letterSpacing: '0.1px', fontWeight: '600' }],
        'label-sm': ['12px', { lineHeight: '16px', letterSpacing: '0.2px', fontWeight: '500' }],
        'mono-metric': ['32px', { lineHeight: '38px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'mono-sm': ['12px', { lineHeight: '16px', letterSpacing: '0px', fontWeight: '500' }],
      },
      transitionDuration: {
        'state-change': '120ms',
        'surface-enter': '220ms',
        'surface-exit': '150ms',
      },
      transitionDelay: {
        'state-change': '0ms',
        'surface-enter': '0ms',
        'surface-exit': '0ms',
      },
      transitionTimingFunction: {
        'state-change': 'ease-out',
        'surface-enter': 'cubic-bezier(0.2, 0, 0, 1)',
        'surface-exit': 'cubic-bezier(0.3, 0, 1, 1)',
      },
    },
  },
};
if (typeof module !== 'undefined') module.exports = globalThis.tailwind.config;
</script>
  <link href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@600;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Red+Hat+Mono:wght@500;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=block" rel="stylesheet">
  <style>
    .material-symbols-outlined { display: inline-block; width: 1em; height: 1em; line-height: 1 !important; box-sizing: content-box; overflow: hidden; white-space: nowrap; direction: ltr; vertical-align: middle; }
    [hidden] { display: none !important; }
  </style>
</head>
<body class="bg-light-surface text-light-on-surface font-body antialiased">
  <div class="min-h-[1024px] flex flex-col md:flex-row" data-stitch-vh="min-h-[1024px]===min-h-screen">
    <!-- Sidebar Kiri (Identik dengan Dashboard) -->
    <aside class="w-full md:w-64 shrink-0 bg-light-surface-container-low border-b md:border-b-0 md:border-r border-light-outline-variant flex flex-col justify-between p-gutter-lg min-h-[1024px]" data-stitch-vh="min-h-[1024px]===min-h-screen">
      <div class="flex flex-col gap-gutter-xl">
        <div class="flex items-center gap-gutter-sm px-gutter-sm">
          <div class="w-9 h-9 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
            <span class="material-symbols-outlined text-headline-sm" aria-hidden="true">search</span>
          </div>
          <div class="flex flex-col">
            <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
            <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">NLP CV Agent</span>
          </div>
        </div>

        <nav aria-label="Navigasi utama" class="flex flex-col gap-gutter-xs">
          <a href="../dashboard-desktop/DashboardRingkasan.html" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container hover:text-light-on-surface transition-colors duration-state-change ease-state-change">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">dashboard</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Ringkasan</span>
          </a>
          <a href="#" aria-current="page" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded bg-light-primary text-light-on-primary">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">document_scanner</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Analisis CV</span>
          </a>
          <a href="../dashboard-desktop/DashboardRingkasan.html#bandingkan-role" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container hover:text-light-on-surface transition-colors duration-state-change ease-state-change">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">work_outline</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Jelajahi Role</span>
          </a>
          <a href="#" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container hover:text-light-on-surface transition-colors duration-state-change ease-state-change">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">history</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Riwayat</span>
          </a>
        </nav>
      </div>

      <div class="flex flex-col gap-gutter-md pt-gutter-lg border-t border-light-outline-variant">
        <div class="p-gutter-md rounded bg-light-surface-container-lowest border border-light-outline-variant flex items-start gap-gutter-sm">
          <span class="material-symbols-outlined text-light-secondary text-title-md shrink-0" aria-hidden="true">verified_user</span>
          <p class="font-body text-body-sm text-light-on-surface-variant text-pretty" data-design-text-token="body-sm">
            Privasi terjaga: teks CV hanya diproses di sesi ini dan tidak disimpan permanen.
          </p>
        </div>

        <div class="flex items-center gap-gutter-md px-gutter-xs">
          <div class="w-9 h-9 rounded-full bg-light-surface-container-highest text-light-primary flex items-center justify-center shrink-0">
            <span class="font-label text-label-lg" data-design-text-token="label-lg">RP</span>
          </div>
          <div class="flex flex-col min-w-0">
            <span class="font-label text-label-lg text-light-on-surface truncate" data-design-text-token="label-lg">Raka Pratama</span>
            <span class="font-body text-body-sm text-light-on-surface-variant truncate" data-design-text-token="body-sm">Mahasiswa Informatika</span>
          </div>
        </div>
      </div>
    </aside>

    <!-- Konten Utama Analisis CV -->
    <main class="flex-1 p-gutter-lg md:p-gutter-xl">
      <div class="max-w-4xl mx-auto flex flex-col gap-section">
        <header class="flex flex-col md:flex-row md:items-center justify-between gap-gutter-md pb-gutter-lg border-b border-light-outline-variant">
          <div class="flex flex-col gap-gutter-xs">
            <h1 class="font-headline text-headline-lg text-light-on-surface" data-design-text-token="headline-lg">Analisis CV bertahap</h1>
            <p class="font-body text-body-md text-light-on-surface-variant" data-design-text-token="body-md">
              Ikuti 3 langkah singkat untuk memeriksa kecocokan CV dengan target role kamu.
            </p>
          </div>

          <!-- Pengalih State untuk Pratinjau (Alur 3 Langkah / State Kosong / State Error) -->
          <div class="flex flex-wrap items-center gap-gutter-xs bg-light-surface-container-low p-gutter-xs rounded border border-light-outline-variant">
            <button type="button" data-view-target="flow" class="view-tab px-gutter-sm py-gutter-xs rounded-sm bg-light-primary text-light-on-primary font-label text-label-sm">
              <span data-design-text-token="label-sm">Alur 3 Langkah</span>
            </button>
            <button type="button" data-view-target="empty" class="view-tab px-gutter-sm py-gutter-xs rounded-sm text-light-on-surface-variant hover:text-light-on-surface font-label text-label-sm">
              <span data-design-text-token="label-sm">State Kosong</span>
            </button>
            <button type="button" data-view-target="error" class="view-tab px-gutter-sm py-gutter-xs rounded-sm text-light-on-surface-variant hover:text-light-on-surface font-label text-label-sm">
              <span data-design-text-token="label-sm">State Error</span>
            </button>
          </div>
        </header>

        <!-- VIEW 1: ALUR 3 LANGKAH -->
        <div id="view-flow" class="flex flex-col gap-section">
          <!-- Stepper Header -->
          <div class="grid grid-cols-3 gap-gutter-md">
            <button type="button" data-step-btn="1" class="step-btn text-left p-gutter-md rounded-md bg-light-surface-container-lowest border border-light-outline-variant flex flex-col gap-gutter-xs">
              <span class="font-mono text-mono-sm text-light-primary" data-design-text-token="mono-sm">Langkah 1 dari 3</span>
              <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Unggah CV</span>
            </button>
            <button type="button" data-step-btn="2" class="step-btn text-left p-gutter-md rounded-md bg-light-surface-container-lowest border border-light-outline-variant flex flex-col gap-gutter-xs">
              <span class="font-mono text-mono-sm text-light-primary" data-design-text-token="mono-sm">Langkah 2 dari 3</span>
              <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Pilih role &amp; level</span>
            </button>
            <button type="button" data-step-btn="3" class="step-btn text-left p-gutter-md rounded-md bg-light-primary text-light-on-primary flex flex-col gap-gutter-xs">
              <span class="font-mono text-mono-sm" data-design-text-token="mono-sm">Langkah 3 dari 3</span>
              <span class="font-label text-label-lg" data-design-text-token="label-lg">Proses &amp; hasil</span>
            </button>
          </div>

          <!-- LANGKAH 1 -->
          <section id="step-panel-1" hidden class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-md">
            <h2 class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Langkah 1 dari 3: Unggah CV kamu</h2>
            <div class="border border-dashed border-light-outline-variant bg-light-surface-container-low rounded p-gutter-xl flex flex-col items-center text-center gap-gutter-sm">
              <span class="material-symbols-outlined text-light-primary text-headline-lg" aria-hidden="true">upload_file</span>
              <p class="font-body text-body-md text-light-on-surface" data-design-text-token="body-md">Pilih berkas PDF, JPG, atau PNG (maks. 5 MB)</p>
              <button type="button" class="px-gutter-lg py-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant font-label text-label-lg text-light-on-surface">
                <span data-design-text-token="label-lg">Pilih file CV</span>
              </button>
            </div>
            <div class="flex items-center justify-between px-gutter-md py-gutter-sm rounded bg-match-tint text-match-text">
              <span class="font-mono text-mono-sm" data-design-text-token="mono-sm">CV_Frontend.pdf — Siap dianalisis</span>
              <button type="button" class="font-label text-label-sm underline" data-go-step="2">Lanjut ke Langkah 2</button>
            </div>
          </section>

          <!-- LANGKAH 2 -->
          <section id="step-panel-2" hidden class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-lg">
            <h2 class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Langkah 2 dari 3: Pilih role dan tingkat pengalaman</h2>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-gutter-lg">
              <label class="flex flex-col gap-gutter-xs">
                <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Role target</span>
                <input type="text" value="Frontend Developer" class="w-full px-gutter-md py-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant font-body text-body-md">
              </label>
              <label class="flex flex-col gap-gutter-xs">
                <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Tingkat pengalaman</span>
                <select class="w-full px-gutter-md py-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant font-body text-body-md">
                  <option selected>Mahasiswa / Fresh Graduate</option>
                  <option>Magang (Intern)</option>
                  <option>Junior (1–2 tahun)</option>
                </select>
              </label>
            </div>
            <div class="flex flex-wrap gap-gutter-sm">
              <span class="px-gutter-md py-gutter-xs rounded-full bg-light-primary text-light-on-primary font-label text-label-lg">Frontend</span>
              <span class="px-gutter-md py-gutter-xs rounded-full bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface-variant font-label text-label-lg">UI/UX</span>
              <span class="px-gutter-md py-gutter-xs rounded-full bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface-variant font-label text-label-lg">Data</span>
            </div>
            <div class="flex justify-end">
              <button type="button" data-go-step="3" class="px-gutter-lg py-gutter-sm rounded bg-light-primary text-light-on-primary font-label text-label-lg">Mulai proses analisis</button>
            </div>
          </section>

          <!-- LANGKAH 3: PROSES BERURUTAN + HASIL AKHIR -->
          <section id="step-panel-3" class="flex flex-col gap-gutter-lg">
            <!-- Status Berurutan (st.status) -->
            <div class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-md">
              <div class="flex items-center justify-between">
                <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Proses analisis NLP selesai</h2>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm" data-design-text-token="label-sm">Selesai dalam 1.8 detik</span>
              </div>
              <div class="grid grid-cols-1 md:grid-cols-3 gap-gutter-md">
                <div class="p-gutter-md rounded bg-light-surface-container-low border border-light-outline-variant flex items-center gap-gutter-sm">
                  <span class="material-symbols-outlined text-light-secondary" aria-hidden="true">check_circle</span>
                  <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Membaca CV</span>
                </div>
                <div class="p-gutter-md rounded bg-light-surface-container-low border border-light-outline-variant flex items-center gap-gutter-sm">
                  <span class="material-symbols-outlined text-light-secondary" aria-hidden="true">check_circle</span>
                  <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Mengekstrak skill</span>
                </div>
                <div class="p-gutter-md rounded bg-light-surface-container-low border border-light-outline-variant flex items-center gap-gutter-sm">
                  <span class="material-symbols-outlined text-light-secondary" aria-hidden="true">check_circle</span>
                  <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Mencocokkan role</span>
                </div>
              </div>
            </div>

            <!-- Hasil Akhir -->
            <div class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-lg">
              <div class="flex flex-col md:flex-row md:items-center justify-between gap-gutter-md pb-gutter-md border-b border-light-outline-variant">
                <div class="flex items-center gap-gutter-md">
                  <span class="font-mono text-mono-metric text-light-on-surface tabular-nums" data-design-text-token="mono-metric">78%</span>
                  <div class="flex flex-col">
                    <span class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Frontend Developer · Cukup cocok</span>
                    <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Berkas: CV_Frontend.pdf (Mahasiswa / Fresh Graduate)</span>
                  </div>
                </div>
                <div class="flex flex-wrap items-center gap-gutter-sm">
                  <button type="button" data-go-step="2" class="px-gutter-md py-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface font-label text-label-lg hover:bg-light-surface-container-low">
                    <span data-design-text-token="label-lg">Analisis role lain</span>
                  </button>
                  <button type="button" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-sm rounded bg-light-primary text-light-on-primary hover:bg-light-primary-container font-label text-label-lg">
                    <span class="material-symbols-outlined text-title-md" aria-hidden="true">download</span>
                    <span data-design-text-token="label-lg">Unduh ringkasan</span>
                  </button>
                </div>
              </div>

              <div class="grid grid-cols-1 md:grid-cols-2 gap-gutter-lg">
                <div class="flex flex-col gap-gutter-sm">
                  <h3 class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Skill yang cocok</h3>
                  <div class="flex flex-wrap gap-gutter-sm">
                    <span class="px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-lg">HTML</span>
                    <span class="px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-lg">CSS</span>
                    <span class="px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-lg">JavaScript</span>
                    <span class="px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-lg">Figma</span>
                  </div>
                </div>
                <div class="flex flex-col gap-gutter-sm">
                  <h3 class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Skill yang perlu dikembangkan</h3>
                  <div class="flex flex-wrap gap-gutter-sm">
                    <span class="px-gutter-md py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-lg">React</span>
                    <span class="px-gutter-md py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-lg">Testing</span>
                    <span class="px-gutter-md py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-lg">Accessibility</span>
                  </div>
                </div>
              </div>

              <div class="p-gutter-md rounded bg-light-surface-container-low border border-light-outline-variant flex flex-col gap-gutter-xs">
                <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Bukti CV &amp; alasan rekomendasi</span>
                <p class="font-body text-body-sm text-light-on-surface-variant text-pretty" data-design-text-token="body-sm">
                  CSS dan JavaScript terdeteksi kuat pada proyek landing page kampus dan validasi form, sedangkan React serta Testing disarankan sebagai langkah belajar terdekat agar portofolio kamu siap untuk posisi magang atau junior.
                </p>
              </div>
            </div>
          </section>
        </div>

        <!-- VIEW 2: STATE KOSONG (PENGGUNA BARU) -->
        <section id="view-empty" hidden class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-xl shadow-sm flex flex-col items-center text-center gap-gutter-lg">
          <div class="w-14 h-14 rounded-full bg-light-surface-container-low text-light-primary flex items-center justify-center">
            <span class="material-symbols-outlined text-headline-lg" aria-hidden="true">upload_file</span>
          </div>
          <div class="flex flex-col gap-gutter-sm max-w-lg">
            <h2 class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Mulai analisis CV pertamamu</h2>
            <p class="font-body text-body-md text-light-on-surface-variant text-pretty" data-design-text-token="body-md">
              Unggah CV dalam format PDF atau gambar untuk mengetahui skill apa yang sudah cocok dengan role impianmu dan apa yang perlu dilatih.
            </p>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-gutter-md w-full text-left">
            <div class="p-gutter-md rounded bg-light-surface-container-low border border-light-outline-variant">
              <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Skor transparan</span>
              <p class="mt-gutter-xs font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Disertai alasan jelas dari kalimat di CV kamu.</p>
            </div>
            <div class="p-gutter-md rounded bg-light-surface-container-low border border-light-outline-variant">
              <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Fokus belajar</span>
              <p class="mt-gutter-xs font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Tahu persis skill gap yang paling penting dikejar.</p>
            </div>
            <div class="p-gutter-md rounded bg-light-surface-container-low border border-light-outline-variant">
              <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Aman &amp; privat</span>
              <p class="mt-gutter-xs font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Hanya diproses di sesi aktif tanpa penyimpanan permanen.</p>
            </div>
          </div>
          <button type="button" data-view-switch="flow" class="inline-flex items-center gap-gutter-sm px-gutter-lg py-gutter-sm rounded bg-light-primary text-light-on-primary hover:bg-light-primary-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">add</span>
            <span data-design-text-token="label-lg">Unggah CV sekarang</span>
          </button>
        </section>

        <!-- VIEW 3: STATE ERROR (TEKS TIDAK TERBACA) -->
        <section id="view-error" hidden class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-xl shadow-sm flex flex-col gap-gutter-lg">
          <div role="alert" data-component-id="alert-error" data-component-type="alert" data-component-variant="error" class="flex items-start gap-gutter-md p-gutter-md rounded-md bg-light-error-container border border-light-error text-light-on-error-container">
            <span class="material-symbols-outlined text-headline-sm shrink-0" aria-hidden="true">error_outline</span>
            <div class="flex flex-col gap-gutter-xs">
              <h2 class="font-title text-title-md" data-design-text-token="title-md">Teks CV belum bisa terbaca</h2>
              <p class="font-body text-body-md text-pretty" data-design-text-token="body-md">
                Berkas mungkin berupa gambar scan yang terlalu buram, PDF yang dikunci kata sandi, atau halaman kosong. Jangan khawatir, kamu bisa mencoba unggah ulang atau menempel teks CV secara manual.
              </p>
            </div>
          </div>

          <div class="flex flex-wrap items-center gap-gutter-md">
            <button type="button" data-view-switch="flow" class="inline-flex items-center gap-gutter-sm px-gutter-lg py-gutter-sm rounded bg-light-primary text-light-on-primary hover:bg-light-primary-container font-label text-label-lg">
              <span class="material-symbols-outlined text-title-md" aria-hidden="true">upload_file</span>
              <span data-design-text-token="label-lg">Unggah ulang file</span>
            </button>
            <button type="button" class="inline-flex items-center gap-gutter-sm px-gutter-lg py-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface hover:bg-light-surface-container-low font-label text-label-lg">
              <span class="material-symbols-outlined text-title-md" aria-hidden="true">content_paste</span>
              <span data-design-text-token="label-lg">Tempel teks secara manual</span>
            </button>
          </div>
        </section>
      </div>
    </main>
  </div>

  <script>
    (function () {
      const viewTabs = document.querySelectorAll('.view-tab');
      const viewFlow = document.getElementById('view-flow');
      const viewEmpty = document.getElementById('view-empty');
      const viewError = document.getElementById('view-error');
      const stepBtns = document.querySelectorAll('.step-btn');
      const stepPanels = {
        '1': document.getElementById('step-panel-1'),
        '2': document.getElementById('step-panel-2'),
        '3': document.getElementById('step-panel-3')
      };

      function switchView(target) {
        viewFlow.hidden = target !== 'flow';
        viewEmpty.hidden = target !== 'empty';
        viewError.hidden = target !== 'error';
        viewTabs.forEach(function (tab) {
          const active = tab.getAttribute('data-view-target') === target;
          tab.classList.toggle('bg-light-primary', active);
          tab.classList.toggle('text-light-on-primary', active);
          tab.classList.toggle('text-light-on-surface-variant', !active);
        });
      }

      function switchStep(step) {
        Object.keys(stepPanels).forEach(function (k) {
          stepPanels[k].hidden = k !== step;
        });
        stepBtns.forEach(function (btn) {
          const active = btn.getAttribute('data-step-btn') === step;
          btn.classList.toggle('bg-light-primary', active);
          btn.classList.toggle('text-light-on-primary', active);
          btn.classList.toggle('bg-light-surface-container-lowest', !active);
          btn.classList.toggle('border', !active);
          btn.classList.toggle('border-light-outline-variant', !active);
        });
      }

      viewTabs.forEach(function (tab) {
        tab.addEventListener('click', function () {
          switchView(tab.getAttribute('data-view-target'));
        });
      });

      document.querySelectorAll('[data-view-switch]').forEach(function (el) {
        el.addEventListener('click', function () {
          switchView(el.getAttribute('data-view-switch'));
        });
      });

      stepBtns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          switchStep(btn.getAttribute('data-step-btn'));
        });
      });

      document.querySelectorAll('[data-go-step]').forEach(function (btn) {
        btn.addEventListener('click', function () {
          switchStep(btn.getAttribute('data-go-step'));
        });
      });
    })();
  </script>


</body></html>

<!-- Lowongin — Dashboard Ringkasan (Mobile) -->
<!DOCTYPE html><html lang="id"><head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lowongin — Dashboard Mobile</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
  <script id="tailwind-config">/** @type {import('tailwindcss').Config} */
globalThis.tailwind = globalThis.tailwind || {};
globalThis.tailwind.config = {
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        'match-tint': '#E6F7F5',
        'match-text': '#005049',
        'gap-tint': '#FFF4E8',
        'gap-text': '#6E3900',
        'light-primary': '#1F108E',
        'light-on-primary': '#FFFFFF',
        'light-primary-container': '#3730A3',
        'light-on-primary-container': '#E2DFFF',
        'light-secondary': '#006A61',
        'light-on-secondary': '#FFFFFF',
        'light-secondary-container': '#B3FFF3',
        'light-on-secondary-container': '#003732',
        'light-tertiary': '#904D00',
        'light-on-tertiary': '#FFFFFF',
        'light-tertiary-container': '#FFEDE3',
        'light-on-tertiary-container': '#4D2600',
        'light-error': '#BA1A1A',
        'light-on-error': '#FFFFFF',
        'light-error-container': '#FFEDEA',
        'light-on-error-container': '#93000A',
        'light-background': '#F8F9FF',
        'light-on-background': '#0B1C30',
        'light-surface': '#F8F9FF',
        'light-surface-dim': '#E5EEFF',
        'light-surface-bright': '#FFFFFF',
        'light-surface-container-lowest': '#FFFFFF',
        'light-surface-container-low': '#F3F6FC',
        'light-surface-container': '#EBF0FA',
        'light-surface-container-high': '#E2E8F5',
        'light-surface-container-highest': '#D3E4FE',
        'light-on-surface': '#0B1C30',
        'light-surface-variant': '#E4E0F1',
        'light-on-surface-variant': '#464553',
        'light-outline': '#777584',
        'light-outline-variant': '#C8C4D5',
        'light-inverse-surface': '#213145',
        'light-inverse-on-surface': '#EAF1FF',
        'light-inverse-primary': '#C3C0FF',
        'light-match': '#006A61',
        'light-on-match': '#FFFFFF',
        'light-match-container': '#B3FFF3',
        'light-on-match-container': '#003732',
        'light-gap': '#904D00',
        'light-on-gap': '#FFFFFF',
        'light-gap-container': '#FFEDE3',
        'light-on-gap-container': '#4D2600',
        'dark-primary': '#C3C0FF',
        'dark-on-primary': '#231691',
        'dark-primary-container': '#3730A3',
        'dark-on-primary-container': '#E2DFFF',
        'dark-secondary': '#6BD8CB',
        'dark-on-secondary': '#003732',
        'dark-secondary-container': '#005049',
        'dark-on-secondary-container': '#B3FFF3',
        'dark-tertiary': '#FFB77D',
        'dark-on-tertiary': '#4D2600',
        'dark-tertiary-container': '#6E3900',
        'dark-on-tertiary-container': '#FFDCC3',
        'dark-error': '#FFB4AB',
        'dark-on-error': '#690005',
        'dark-error-container': '#93000A',
        'dark-on-error-container': '#FFDAD6',
        'dark-background': '#0B1C30',
        'dark-on-background': '#EAF1FF',
        'dark-surface': '#0B1C30',
        'dark-surface-dim': '#0B1C30',
        'dark-surface-bright': '#213145',
        'dark-surface-container-lowest': '#081526',
        'dark-surface-container-low': '#102238',
        'dark-surface-container': '#162A42',
        'dark-surface-container-high': '#1E344F',
        'dark-surface-container-highest': '#28405E',
        'dark-on-surface': '#EAF1FF',
        'dark-surface-variant': '#464553',
        'dark-on-surface-variant': '#C8C4D5',
        'dark-outline': '#918F9E',
        'dark-outline-variant': '#464553',
        'dark-inverse-surface': '#EAF1FF',
        'dark-inverse-on-surface': '#213145',
        'dark-inverse-primary': '#544FC0',
        'dark-match': '#52DBCB',
        'dark-on-match': '#003732',
        'dark-match-container': '#005049',
        'dark-on-match-container': '#B3FFF3',
        'dark-gap': '#FFB77D',
        'dark-on-gap': '#4D2600',
        'dark-gap-container': '#6E3900',
        'dark-on-gap-container': '#FFDCC3',
      },
      borderRadius: {
        'sm': '6px',
        'DEFAULT': '8px',
        'md': '12px',
        'lg': '16px',
        'full': '9999px',
      },
      spacing: {
        'gutter-xs': '4px',
        'gutter-sm': '8px',
        'gutter-md': '16px',
        'gutter-lg': '24px',
        'gutter-xl': '32px',
        'section': '32px',
        'page-margin': '24px',
      },
      fontFamily: {
        'display': ['"Wix Madefor Display"', 'sans-serif'],
        'headline': ['"Wix Madefor Display"', 'sans-serif'],
        'title': ['"Instrument Sans"', 'sans-serif'],
        'body': ['"Instrument Sans"', 'sans-serif'],
        'label': ['"Instrument Sans"', 'sans-serif'],
        'mono': ['"Red Hat Mono"', 'monospace'],
      },
      fontSize: {
        'display-md': ['36px', { lineHeight: '44px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'display-md-mobile': ['28px', { lineHeight: '34px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg': ['28px', { lineHeight: '36px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg-mobile': ['22px', { lineHeight: '28px', letterSpacing: '-0.2px', fontWeight: '700' }],
        'headline-sm': ['20px', { lineHeight: '28px', letterSpacing: '-0.1px', fontWeight: '600' }],
        'title-md': ['16px', { lineHeight: '24px', letterSpacing: '0px', fontWeight: '600' }],
        'body-md': ['15px', { lineHeight: '22px', letterSpacing: '0px', fontWeight: '400' }],
        'body-sm': ['13px', { lineHeight: '20px', letterSpacing: '0px', fontWeight: '400' }],
        'label-lg': ['14px', { lineHeight: '20px', letterSpacing: '0.1px', fontWeight: '600' }],
        'label-sm': ['12px', { lineHeight: '16px', letterSpacing: '0.2px', fontWeight: '500' }],
        'mono-metric': ['32px', { lineHeight: '38px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'mono-sm': ['12px', { lineHeight: '16px', letterSpacing: '0px', fontWeight: '500' }],
      },
      transitionDuration: {
        'state-change': '120ms',
        'surface-enter': '220ms',
        'surface-exit': '150ms',
      },
      transitionDelay: {
        'state-change': '0ms',
        'surface-enter': '0ms',
        'surface-exit': '0ms',
      },
      transitionTimingFunction: {
        'state-change': 'ease-out',
        'surface-enter': 'cubic-bezier(0.2, 0, 0, 1)',
        'surface-exit': 'cubic-bezier(0.3, 0, 1, 1)',
      },
    },
  },
};
if (typeof module !== 'undefined') module.exports = globalThis.tailwind.config;
</script>
  <link href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@600;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Red+Hat+Mono:wght@500;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=block" rel="stylesheet">
  <style>
    .material-symbols-outlined { display: inline-block; width: 1em; height: 1em; line-height: 1 !important; box-sizing: content-box; overflow: hidden; white-space: nowrap; direction: ltr; vertical-align: middle; }
    [hidden] { display: none !important; }
  </style>
</head>
<body class="bg-light-surface text-light-on-surface font-body antialiased">
  <div class="min-h-[884px] flex flex-col" data-stitch-vh="min-h-[884px]===min-h-screen">
    <!-- Top Bar Ringkas Mobile (Hamburger Sidebar ala Streamlit) -->
    <header class="sticky top-0 z-20 bg-light-surface-container-lowest border-b border-light-outline-variant px-gutter-md py-gutter-sm flex items-center justify-between gap-gutter-sm">
      <div class="flex items-center gap-gutter-sm">
        <button id="btn-open-sidebar" type="button" aria-label="Buka menu navigasi" aria-controls="mobile-sidebar" aria-expanded="false" class="w-9 h-9 rounded flex items-center justify-center text-light-on-surface hover:bg-light-surface-container-low">
          <span class="material-symbols-outlined text-headline-sm" aria-hidden="true">menu</span>
        </button>
        <div class="w-8 h-8 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
          <span class="material-symbols-outlined text-title-md" aria-hidden="true">search</span>
        </div>
        <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
      </div>
      <div class="flex items-center gap-gutter-xs">
        <span class="material-symbols-outlined text-light-secondary text-title-md" aria-hidden="true">verified_user</span>
        <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">Raka P.</span>
      </div>
    </header>

    <!-- Slide-over Sidebar Drawer (Streamlit Native Pattern) -->
    <div id="mobile-sidebar-backdrop" hidden class="fixed inset-0 z-40 bg-light-on-surface/40"></div>
    <aside id="mobile-sidebar" hidden aria-label="Navigasi utama" class="fixed inset-y-0 left-0 z-50 w-72 max-w-[85vw] bg-light-surface-container-low border-r border-light-outline-variant p-gutter-md flex flex-col justify-between gap-gutter-lg shadow-lg">
      <div class="flex flex-col gap-gutter-lg">
        <div class="flex items-center justify-between gap-gutter-sm">
          <div class="flex items-center gap-gutter-sm">
            <div class="w-9 h-9 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-title-md" aria-hidden="true">search</span>
            </div>
            <div class="flex flex-col">
              <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
              <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">NLP CV Agent</span>
            </div>
          </div>
          <button id="btn-close-sidebar" type="button" aria-label="Tutup menu navigasi" class="w-8 h-8 rounded flex items-center justify-center text-light-on-surface-variant hover:bg-light-surface-container">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">close</span>
          </button>
        </div>

        <nav class="flex flex-col gap-gutter-xs">
          <a href="#" aria-current="page" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded bg-light-surface-container-highest text-light-primary font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">dashboard</span>
            <span data-design-text-token="label-lg">Ringkasan</span>
          </a>
          <a href="../analisis-cv-mobile/AnalisisCVMobile.html" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">document_scanner</span>
            <span data-design-text-token="label-lg">Analisis CV</span>
          </a>
          <a href="../jelajahi-role-mobile/JelajahiRoleMobile.html" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">work_outline</span>
            <span data-design-text-token="label-lg">Jelajahi Role</span>
          </a>
          <a href="../riwayat-analisis-mobile/RiwayatAnalisisMobile.html" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">history</span>
            <span data-design-text-token="label-lg">Riwayat</span>
          </a>
        </nav>
      </div>

      <div class="flex flex-col gap-gutter-md pt-gutter-md border-t border-light-outline-variant">
        <div class="flex items-start gap-gutter-sm p-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant">
          <span class="material-symbols-outlined text-light-secondary text-title-md shrink-0" aria-hidden="true">verified_user</span>
          <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
            CV diproses di sesi aktif dan tidak disimpan permanen.
          </p>
        </div>
        <div class="flex items-center gap-gutter-sm px-gutter-xs">
          <div class="w-9 h-9 rounded-full bg-light-primary text-light-on-primary flex items-center justify-center font-label text-label-sm shrink-0">RP</div>
          <div class="flex flex-col min-w-0">
            <span class="font-label text-label-lg text-light-on-surface truncate" data-design-text-token="label-lg">Raka Pratama</span>
            <span class="font-body text-body-sm text-light-on-surface-variant truncate" data-design-text-token="body-sm">Mahasiswa Informatika</span>
          </div>
        </div>
      </div>
    </aside>

    <!-- Konten Utama Satu Kolom -->
    <main class="flex-1 p-gutter-md flex flex-col gap-gutter-lg">
      <!-- Sapaan & Tombol Utama -->
      <section class="flex flex-col gap-gutter-sm">
        <h1 class="font-headline text-headline-lg-mobile text-light-on-surface text-balance" data-design-text-token="headline-lg-mobile">
          Halo, siap cari peluang yang cocok?
        </h1>
        <p class="font-body text-body-sm text-light-on-surface-variant text-pretty" data-design-text-token="body-sm">
          Cek kecocokan CV dengan role target secara transparan.
        </p>
        <button type="button" class="w-full inline-flex items-center justify-center gap-gutter-sm px-gutter-md py-gutter-sm rounded bg-light-primary text-light-on-primary hover:bg-light-primary-container font-label text-label-lg">
          <span class="material-symbols-outlined text-title-md" aria-hidden="true">add</span>
          <span data-design-text-token="label-lg">Analisis CV baru</span>
        </button>
      </section>

      <!-- Skor Kecocokan 78% (Metrik & Progress Bar Native Streamlit) -->
      <section aria-label="Skor kecocokan CV" class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
        <div class="flex items-center justify-between gap-gutter-sm">
          <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">Skor kecocokan</span>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm" data-design-text-token="label-sm">Cukup cocok</span>
        </div>
        <div class="flex items-baseline justify-between gap-gutter-sm">
          <span class="font-mono text-mono-metric text-light-on-surface tabular-nums" data-design-text-token="mono-metric">78%</span>
          <span class="font-title text-title-md text-light-on-surface truncate" data-design-text-token="title-md">Frontend Developer</span>
        </div>
        <div class="w-full h-2.5 rounded-full bg-light-surface-container overflow-hidden" role="progressbar" aria-valuenow="78" aria-valuemin="0" aria-valuemax="100" aria-label="Persentase kecocokan CV">
          <div class="h-full bg-light-secondary rounded-full" style="width: 78%"></div>
        </div>
        <span class="font-mono text-mono-sm text-light-on-surface-variant truncate" data-design-text-token="mono-sm">CV_Frontend.pdf</span>
      </section>

      <!-- Kartu Unggah & Target Ringkas -->
      <section class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-md">
        <div class="flex items-center justify-between gap-gutter-sm">
          <span class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">CV &amp; Target Role</span>
          <button type="button" class="font-label text-label-sm text-light-primary">Tempel teks CV</button>
        </div>

        <div class="flex items-center justify-between gap-gutter-sm px-gutter-sm py-gutter-xs rounded bg-match-tint text-match-text">
          <span class="font-mono text-mono-sm truncate" data-design-text-token="mono-sm">CV_Frontend.pdf — Siap dianalisis</span>
          <button type="button" aria-label="Hapus CV" class="p-gutter-xs text-match-text hover:text-light-error">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">delete</span>
          </button>
        </div>

        <div class="flex flex-wrap gap-gutter-xs">
          <button type="button" aria-pressed="true" class="px-gutter-md py-gutter-xs rounded-full bg-light-primary text-light-on-primary font-label text-label-sm">Frontend</button>
          <button type="button" aria-pressed="false" class="px-gutter-md py-gutter-xs rounded-full bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface-variant font-label text-label-sm">UI/UX</button>
          <button type="button" aria-pressed="false" class="px-gutter-md py-gutter-xs rounded-full bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface-variant font-label text-label-sm">Data</button>
        </div>

        <button type="button" class="w-full inline-flex items-center justify-center gap-gutter-xs px-gutter-md py-gutter-sm rounded bg-light-primary text-light-on-primary font-label text-label-lg">
          <span class="material-symbols-outlined text-title-md" aria-hidden="true">play_arrow</span>
          <span data-design-text-token="label-lg">Mulai analisis</span>
        </button>
      </section>

      <!-- Skill Cocok (Chip Membungkus Otomatis) -->
      <section class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
        <div class="flex items-center justify-between">
          <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Skill yang cocok</h2>
          <span class="font-mono text-mono-sm text-match-text tabular-nums" data-design-text-token="mono-sm">4 skill</span>
        </div>
        <div class="flex flex-wrap gap-gutter-sm">
          <span class="px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">HTML</span>
          <span class="px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">CSS</span>
          <span class="px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">JavaScript</span>
          <span class="px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">Figma</span>
        </div>
      </section>

      <!-- Skill Perlu Dikembangkan -->
      <section class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
        <div class="flex items-center justify-between">
          <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Perlu dikembangkan</h2>
          <span class="font-mono text-mono-sm text-gap-text tabular-nums" data-design-text-token="mono-sm">3 skill</span>
        </div>
        <div class="flex flex-wrap gap-gutter-sm">
          <span class="px-gutter-md py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">React</span>
          <span class="px-gutter-md py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Testing</span>
          <span class="px-gutter-md py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Accessibility</span>
        </div>
      </section>

      <!-- Kenapa hasil ini? -->
      <section class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
        <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Kenapa hasil ini?</h2>
        <details open class="rounded border border-light-outline-variant bg-light-surface-container-low p-gutter-sm">
          <summary class="font-label text-label-sm text-light-on-surface cursor-pointer">CSS disebut dalam proyek landing page</summary>
          <p class="mt-gutter-xs font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Bukti CV: “Membangun landing page responsif dengan HTML5 dan CSS Flexbox/Grid.”</p>
        </details>
        <details class="rounded border border-light-outline-variant bg-light-surface-container-low p-gutter-sm">
          <summary class="font-label text-label-sm text-light-on-surface cursor-pointer">Pengalaman React belum ditemukan</summary>
          <p class="mt-gutter-xs font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Belum ada penyebutan library React atau pengujian unit di CV.</p>
        </details>
      </section>

      <!-- Bandingkan Role (Kartu Tumpuk, Tanpa Tabel Lebar) -->
      <section class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
        <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Bandingkan role lain</h2>
        <div class="flex flex-col gap-gutter-sm">
          <div class="p-gutter-sm rounded bg-light-surface-container-low border border-light-outline-variant flex items-center justify-between">
            <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Frontend Developer</span>
            <span class="font-mono text-mono-sm text-match-text tabular-nums" data-design-text-token="mono-sm">78%</span>
          </div>
          <div class="p-gutter-sm rounded bg-light-surface-container-low border border-light-outline-variant flex items-center justify-between">
            <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">UI/UX Designer</span>
            <span class="font-mono text-mono-sm text-match-text tabular-nums" data-design-text-token="mono-sm">71%</span>
          </div>
          <div class="p-gutter-sm rounded bg-light-surface-container-low border border-light-outline-variant flex items-center justify-between">
            <span class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Data Analyst</span>
            <span class="font-mono text-mono-sm text-light-on-surface-variant tabular-nums" data-design-text-token="mono-sm">42%</span>
          </div>
        </div>
      </section>

      <!-- Langkah Berikutnya & Info OCR -->
      <section class="bg-light-surface-container-low border border-light-outline-variant rounded-md p-gutter-md flex flex-col gap-gutter-sm">
        <span class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Langkah berikutnya</span>
        <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
          Prioritaskan belajar React dasar lalu tambahkan unit test sederhana.
        </p>
        <button type="button" class="w-full py-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant text-light-primary font-label text-label-lg">
          <span data-design-text-token="label-lg">Lihat roadmap skill</span>
        </button>
        <p class="font-body text-body-sm text-light-on-surface-variant pt-gutter-xs" data-design-text-token="body-sm">
          OCR hanya dipakai untuk CV gambar/scan. Skor adalah panduan belajar, bukan jaminan diterima.
        </p>
      </section>
    </main>

  </div>

  <script>
    (function () {
      const openBtn = document.getElementById('btn-open-sidebar');
      const closeBtn = document.getElementById('btn-close-sidebar');
      const sidebar = document.getElementById('mobile-sidebar');
      const backdrop = document.getElementById('mobile-sidebar-backdrop');
      if (!openBtn || !closeBtn || !sidebar || !backdrop) return;
      function toggleSidebar(open) {
        sidebar.hidden = !open;
        backdrop.hidden = !open;
        openBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      }
      openBtn.addEventListener('click', function () { toggleSidebar(true); });
      closeBtn.addEventListener('click', function () { toggleSidebar(false); });
      backdrop.addEventListener('click', function () { toggleSidebar(false); });
    })();
  </script>


</body></html>

<!-- Lowongin — Analisis CV & State (Mobile) -->
<!DOCTYPE html><html lang="id"><head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lowongin — Analisis CV &amp; State Mobile</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
  <script id="tailwind-config">/** @type {import('tailwindcss').Config} */
globalThis.tailwind = globalThis.tailwind || {};
globalThis.tailwind.config = {
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        'match-tint': '#E6F7F5',
        'match-text': '#005049',
        'gap-tint': '#FFF4E8',
        'gap-text': '#6E3900',
        'light-primary': '#1F108E',
        'light-on-primary': '#FFFFFF',
        'light-primary-container': '#3730A3',
        'light-on-primary-container': '#E2DFFF',
        'light-secondary': '#006A61',
        'light-on-secondary': '#FFFFFF',
        'light-secondary-container': '#B3FFF3',
        'light-on-secondary-container': '#003732',
        'light-tertiary': '#904D00',
        'light-on-tertiary': '#FFFFFF',
        'light-tertiary-container': '#FFEDE3',
        'light-on-tertiary-container': '#4D2600',
        'light-error': '#BA1A1A',
        'light-on-error': '#FFFFFF',
        'light-error-container': '#FFEDEA',
        'light-on-error-container': '#93000A',
        'light-background': '#F8F9FF',
        'light-on-background': '#0B1C30',
        'light-surface': '#F8F9FF',
        'light-surface-dim': '#E5EEFF',
        'light-surface-bright': '#FFFFFF',
        'light-surface-container-lowest': '#FFFFFF',
        'light-surface-container-low': '#F3F6FC',
        'light-surface-container': '#EBF0FA',
        'light-surface-container-high': '#E2E8F5',
        'light-surface-container-highest': '#D3E4FE',
        'light-on-surface': '#0B1C30',
        'light-surface-variant': '#E4E0F1',
        'light-on-surface-variant': '#464553',
        'light-outline': '#777584',
        'light-outline-variant': '#C8C4D5',
        'light-inverse-surface': '#213145',
        'light-inverse-on-surface': '#EAF1FF',
        'light-inverse-primary': '#C3C0FF',
        'light-match': '#006A61',
        'light-on-match': '#FFFFFF',
        'light-match-container': '#B3FFF3',
        'light-on-match-container': '#003732',
        'light-gap': '#904D00',
        'light-on-gap': '#FFFFFF',
        'light-gap-container': '#FFEDE3',
        'light-on-gap-container': '#4D2600',
        'dark-primary': '#C3C0FF',
        'dark-on-primary': '#231691',
        'dark-primary-container': '#3730A3',
        'dark-on-primary-container': '#E2DFFF',
        'dark-secondary': '#6BD8CB',
        'dark-on-secondary': '#003732',
        'dark-secondary-container': '#005049',
        'dark-on-secondary-container': '#B3FFF3',
        'dark-tertiary': '#FFB77D',
        'dark-on-tertiary': '#4D2600',
        'dark-tertiary-container': '#6E3900',
        'dark-on-tertiary-container': '#FFDCC3',
        'dark-error': '#FFB4AB',
        'dark-on-error': '#690005',
        'dark-error-container': '#93000A',
        'dark-on-error-container': '#FFDAD6',
        'dark-background': '#0B1C30',
        'dark-on-background': '#EAF1FF',
        'dark-surface': '#0B1C30',
        'dark-surface-dim': '#0B1C30',
        'dark-surface-bright': '#213145',
        'dark-surface-container-lowest': '#081526',
        'dark-surface-container-low': '#102238',
        'dark-surface-container': '#162A42',
        'dark-surface-container-high': '#1E344F',
        'dark-surface-container-highest': '#28405E',
        'dark-on-surface': '#EAF1FF',
        'dark-surface-variant': '#464553',
        'dark-on-surface-variant': '#C8C4D5',
        'dark-outline': '#918F9E',
        'dark-outline-variant': '#464553',
        'dark-inverse-surface': '#EAF1FF',
        'dark-inverse-on-surface': '#213145',
        'dark-inverse-primary': '#544FC0',
        'dark-match': '#52DBCB',
        'dark-on-match': '#003732',
        'dark-match-container': '#005049',
        'dark-on-match-container': '#B3FFF3',
        'dark-gap': '#FFB77D',
        'dark-on-gap': '#4D2600',
        'dark-gap-container': '#6E3900',
        'dark-on-gap-container': '#FFDCC3',
      },
      borderRadius: {
        'sm': '6px',
        'DEFAULT': '8px',
        'md': '12px',
        'lg': '16px',
        'full': '9999px',
      },
      spacing: {
        'gutter-xs': '4px',
        'gutter-sm': '8px',
        'gutter-md': '16px',
        'gutter-lg': '24px',
        'gutter-xl': '32px',
        'section': '32px',
        'page-margin': '24px',
      },
      fontFamily: {
        'display': ['"Wix Madefor Display"', 'sans-serif'],
        'headline': ['"Wix Madefor Display"', 'sans-serif'],
        'title': ['"Instrument Sans"', 'sans-serif'],
        'body': ['"Instrument Sans"', 'sans-serif'],
        'label': ['"Instrument Sans"', 'sans-serif'],
        'mono': ['"Red Hat Mono"', 'monospace'],
      },
      fontSize: {
        'display-md': ['36px', { lineHeight: '44px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'display-md-mobile': ['28px', { lineHeight: '34px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg': ['28px', { lineHeight: '36px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg-mobile': ['22px', { lineHeight: '28px', letterSpacing: '-0.2px', fontWeight: '700' }],
        'headline-sm': ['20px', { lineHeight: '28px', letterSpacing: '-0.1px', fontWeight: '600' }],
        'title-md': ['16px', { lineHeight: '24px', letterSpacing: '0px', fontWeight: '600' }],
        'body-md': ['15px', { lineHeight: '22px', letterSpacing: '0px', fontWeight: '400' }],
        'body-sm': ['13px', { lineHeight: '20px', letterSpacing: '0px', fontWeight: '400' }],
        'label-lg': ['14px', { lineHeight: '20px', letterSpacing: '0.1px', fontWeight: '600' }],
        'label-sm': ['12px', { lineHeight: '16px', letterSpacing: '0.2px', fontWeight: '500' }],
        'mono-metric': ['32px', { lineHeight: '38px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'mono-sm': ['12px', { lineHeight: '16px', letterSpacing: '0px', fontWeight: '500' }],
      },
      transitionDuration: {
        'state-change': '120ms',
        'surface-enter': '220ms',
        'surface-exit': '150ms',
      },
      transitionDelay: {
        'state-change': '0ms',
        'surface-enter': '0ms',
        'surface-exit': '0ms',
      },
      transitionTimingFunction: {
        'state-change': 'ease-out',
        'surface-enter': 'cubic-bezier(0.2, 0, 0, 1)',
        'surface-exit': 'cubic-bezier(0.3, 0, 1, 1)',
      },
    },
  },
};
if (typeof module !== 'undefined') module.exports = globalThis.tailwind.config;
</script>
  <link href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@600;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Red+Hat+Mono:wght@500;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=block" rel="stylesheet">
  <style>
    .material-symbols-outlined { display: inline-block; width: 1em; height: 1em; line-height: 1 !important; box-sizing: content-box; overflow: hidden; white-space: nowrap; direction: ltr; vertical-align: middle; }
    [hidden] { display: none !important; }
  </style>
</head>
<body class="bg-light-surface text-light-on-surface font-body antialiased">
  <div class="min-h-[884px] flex flex-col" data-stitch-vh="min-h-[884px]===min-h-screen">
    <!-- Top Bar Ringkas Mobile (Hamburger Sidebar ala Streamlit) -->
    <header class="sticky top-0 z-20 bg-light-surface-container-lowest border-b border-light-outline-variant px-gutter-md py-gutter-sm flex items-center justify-between gap-gutter-sm">
      <div class="flex items-center gap-gutter-sm">
        <button id="btn-open-sidebar" type="button" aria-label="Buka menu navigasi" aria-controls="mobile-sidebar" aria-expanded="false" class="w-9 h-9 rounded flex items-center justify-center text-light-on-surface hover:bg-light-surface-container-low">
          <span class="material-symbols-outlined text-headline-sm" aria-hidden="true">menu</span>
        </button>
        <div class="w-8 h-8 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
          <span class="material-symbols-outlined text-title-md" aria-hidden="true">search</span>
        </div>
        <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
      </div>
      <div class="flex items-center gap-gutter-xs">
        <span class="material-symbols-outlined text-light-secondary text-title-md" aria-hidden="true">verified_user</span>
        <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">Raka P.</span>
      </div>
    </header>

    <!-- Slide-over Sidebar Drawer (Streamlit Native Pattern) -->
    <div id="mobile-sidebar-backdrop" hidden class="fixed inset-0 z-40 bg-light-on-surface/40"></div>
    <aside id="mobile-sidebar" hidden aria-label="Navigasi utama" class="fixed inset-y-0 left-0 z-50 w-72 max-w-[85vw] bg-light-surface-container-low border-r border-light-outline-variant p-gutter-md flex flex-col justify-between gap-gutter-lg shadow-lg">
      <div class="flex flex-col gap-gutter-lg">
        <div class="flex items-center justify-between gap-gutter-sm">
          <div class="flex items-center gap-gutter-sm">
            <div class="w-9 h-9 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-title-md" aria-hidden="true">search</span>
            </div>
            <div class="flex flex-col">
              <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
              <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">NLP CV Agent</span>
            </div>
          </div>
          <button id="btn-close-sidebar" type="button" aria-label="Tutup menu navigasi" class="w-8 h-8 rounded flex items-center justify-center text-light-on-surface-variant hover:bg-light-surface-container">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">close</span>
          </button>
        </div>

        <nav class="flex flex-col gap-gutter-xs">
          <a href="../dashboard-mobile/DashboardMobile.html" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">dashboard</span>
            <span data-design-text-token="label-lg">Ringkasan</span>
          </a>
          <a href="#" aria-current="page" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded bg-light-surface-container-highest text-light-primary font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">document_scanner</span>
            <span data-design-text-token="label-lg">Analisis CV</span>
          </a>
          <a href="../jelajahi-role-mobile/JelajahiRoleMobile.html" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">work_outline</span>
            <span data-design-text-token="label-lg">Jelajahi Role</span>
          </a>
          <a href="../riwayat-analisis-mobile/RiwayatAnalisisMobile.html" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">history</span>
            <span data-design-text-token="label-lg">Riwayat</span>
          </a>
        </nav>
      </div>

      <div class="flex flex-col gap-gutter-md pt-gutter-md border-t border-light-outline-variant">
        <div class="flex items-start gap-gutter-sm p-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant">
          <span class="material-symbols-outlined text-light-secondary text-title-md shrink-0" aria-hidden="true">verified_user</span>
          <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
            CV diproses di sesi aktif dan tidak disimpan permanen.
          </p>
        </div>
        <div class="flex items-center gap-gutter-sm px-gutter-xs">
          <div class="w-9 h-9 rounded-full bg-light-primary text-light-on-primary flex items-center justify-center font-label text-label-sm shrink-0">RP</div>
          <div class="flex flex-col min-w-0">
            <span class="font-label text-label-lg text-light-on-surface truncate" data-design-text-token="label-lg">Raka Pratama</span>
            <span class="font-body text-body-sm text-light-on-surface-variant truncate" data-design-text-token="body-sm">Mahasiswa Informatika</span>
          </div>
        </div>
      </div>
    </aside>

    <main class="flex-1 p-gutter-md flex flex-col gap-gutter-lg">
      <div class="flex flex-col gap-gutter-sm">
        <h1 class="font-headline text-headline-lg-mobile text-light-on-surface" data-design-text-token="headline-lg-mobile">Analisis CV</h1>
        <div class="grid grid-cols-3 gap-gutter-xs bg-light-surface-container-low p-gutter-xs rounded border border-light-outline-variant">
          <button type="button" data-mview="flow" class="mview-btn py-gutter-xs rounded-sm bg-light-primary text-light-on-primary font-label text-label-sm">3 Langkah</button>
          <button type="button" data-mview="empty" class="mview-btn py-gutter-xs rounded-sm text-light-on-surface-variant font-label text-label-sm">Kosong</button>
          <button type="button" data-mview="error" class="mview-btn py-gutter-xs rounded-sm text-light-on-surface-variant font-label text-label-sm">Error</button>
        </div>
      </div>

      <!-- VIEW: 3 LANGKAH -->
      <div id="mview-flow" class="flex flex-col gap-gutter-md">
        <div class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
          <span class="font-mono text-mono-sm text-light-primary" data-design-text-token="mono-sm">Langkah 3 dari 3 · Selesai</span>
          <div class="flex flex-col gap-gutter-xs">
            <div class="flex items-center gap-gutter-sm text-light-on-surface">
              <span class="material-symbols-outlined text-light-secondary text-title-md" aria-hidden="true">check_circle</span>
              <span class="font-body text-body-sm" data-design-text-token="body-sm">Membaca CV</span>
            </div>
            <div class="flex items-center gap-gutter-sm text-light-on-surface">
              <span class="material-symbols-outlined text-light-secondary text-title-md" aria-hidden="true">check_circle</span>
              <span class="font-body text-body-sm" data-design-text-token="body-sm">Mengekstrak skill</span>
            </div>
            <div class="flex items-center gap-gutter-sm text-light-on-surface">
              <span class="material-symbols-outlined text-light-secondary text-title-md" aria-hidden="true">check_circle</span>
              <span class="font-body text-body-sm" data-design-text-token="body-sm">Mencocokkan role</span>
            </div>
          </div>
        </div>

        <div class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-md">
          <div class="flex items-center justify-between">
            <div>
              <span class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Frontend Developer</span>
              <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Cukup cocok · CV_Frontend.pdf</p>
            </div>
            <span class="font-mono text-headline-lg-mobile text-light-on-surface tabular-nums" data-design-text-token="headline-lg-mobile">78%</span>
          </div>

          <div class="flex flex-col gap-gutter-xs">
            <span class="font-label text-label-sm text-light-on-surface" data-design-text-token="label-sm">Skill cocok</span>
            <div class="flex flex-wrap gap-gutter-xs">
              <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">HTML</span>
              <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">CSS</span>
              <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">JavaScript</span>
              <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">Figma</span>
            </div>
          </div>

          <div class="flex flex-col gap-gutter-xs">
            <span class="font-label text-label-sm text-light-on-surface" data-design-text-token="label-sm">Perlu dikembangkan</span>
            <div class="flex flex-wrap gap-gutter-xs">
              <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">React</span>
              <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Testing</span>
              <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Accessibility</span>
            </div>
          </div>

          <div class="flex flex-col gap-gutter-sm pt-gutter-xs">
            <button type="button" class="w-full py-gutter-sm rounded bg-light-primary text-light-on-primary font-label text-label-lg">Unduh ringkasan</button>
            <button type="button" class="w-full py-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface font-label text-label-lg">Analisis role lain</button>
          </div>
        </div>
      </div>

      <!-- VIEW: STATE KOSONG -->
      <div id="mview-empty" hidden class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col items-center text-center gap-gutter-md">
        <div class="w-12 h-12 rounded-full bg-light-surface-container-low text-light-primary flex items-center justify-center">
          <span class="material-symbols-outlined text-headline-sm" aria-hidden="true">upload_file</span>
        </div>
        <h2 class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Mulai analisis CV pertamamu</h2>
        <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
          Unggah PDF atau gambar CV untuk melihat skor kecocokan dan rekomendasi skill belajar.
        </p>
        <button type="button" class="w-full py-gutter-sm rounded bg-light-primary text-light-on-primary font-label text-label-lg">Unggah CV sekarang</button>
      </div>

      <!-- VIEW: STATE ERROR -->
      <div id="mview-error" hidden class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-md">
        <div role="alert" class="p-gutter-md rounded bg-light-error-container border border-light-error text-light-on-error-container flex items-start gap-gutter-sm">
          <span class="material-symbols-outlined text-title-md shrink-0" aria-hidden="true">error_outline</span>
          <div class="flex flex-col gap-gutter-xs">
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Teks CV belum bisa terbaca</span>
            <span class="font-body text-body-sm" data-design-text-token="body-sm">Pastikan file tidak buram atau terkunci kata sandi.</span>
          </div>
        </div>
        <button type="button" class="w-full py-gutter-sm rounded bg-light-primary text-light-on-primary font-label text-label-lg">Unggah ulang file</button>
        <button type="button" class="w-full py-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface font-label text-label-lg">Tempel teks manual</button>
      </div>
    </main>

  </div>

  <script>
    (function () {
      const openBtn = document.getElementById('btn-open-sidebar');
      const closeBtn = document.getElementById('btn-close-sidebar');
      const sidebar = document.getElementById('mobile-sidebar');
      const backdrop = document.getElementById('mobile-sidebar-backdrop');
      if (openBtn && closeBtn && sidebar && backdrop) {
        function toggleSidebar(open) {
          sidebar.hidden = !open;
          backdrop.hidden = !open;
          openBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
        }
        openBtn.addEventListener('click', function () { toggleSidebar(true); });
        closeBtn.addEventListener('click', function () { toggleSidebar(false); });
        backdrop.addEventListener('click', function () { toggleSidebar(false); });
      }

      const btns = document.querySelectorAll('.mview-btn');
      const views = {
        flow: document.getElementById('mview-flow'),
        empty: document.getElementById('mview-empty'),
        error: document.getElementById('mview-error')
      };
      btns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          const target = btn.getAttribute('data-mview');
          Object.keys(views).forEach(function (k) {
            views[k].hidden = k !== target;
          });
          btns.forEach(function (b) {
            const active = b.getAttribute('data-mview') === target;
            b.classList.toggle('bg-light-primary', active);
            b.classList.toggle('text-light-on-primary', active);
            b.classList.toggle('text-light-on-surface-variant', !active);
          });
        });
      });
    })();
  </script>


</body></html>

<!-- Lowongin — Jelajahi Role (Desktop) -->
<!DOCTYPE html><html lang="id"><head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lowongin — Jelajahi Role</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
  <script id="tailwind-config">/** @type {import('tailwindcss').Config} */
globalThis.tailwind = globalThis.tailwind || {};
globalThis.tailwind.config = {
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        'match-tint': '#E6F7F5',
        'match-text': '#005049',
        'gap-tint': '#FFF4E8',
        'gap-text': '#6E3900',
        'light-primary': '#1F108E',
        'light-on-primary': '#FFFFFF',
        'light-primary-container': '#3730A3',
        'light-on-primary-container': '#E2DFFF',
        'light-secondary': '#006A61',
        'light-on-secondary': '#FFFFFF',
        'light-secondary-container': '#B3FFF3',
        'light-on-secondary-container': '#003732',
        'light-tertiary': '#904D00',
        'light-on-tertiary': '#FFFFFF',
        'light-tertiary-container': '#FFEDE3',
        'light-on-tertiary-container': '#4D2600',
        'light-error': '#BA1A1A',
        'light-on-error': '#FFFFFF',
        'light-error-container': '#FFEDEA',
        'light-on-error-container': '#93000A',
        'light-background': '#F8F9FF',
        'light-on-background': '#0B1C30',
        'light-surface': '#F8F9FF',
        'light-surface-dim': '#E5EEFF',
        'light-surface-bright': '#FFFFFF',
        'light-surface-container-lowest': '#FFFFFF',
        'light-surface-container-low': '#F3F6FC',
        'light-surface-container': '#EBF0FA',
        'light-surface-container-high': '#E2E8F5',
        'light-surface-container-highest': '#D3E4FE',
        'light-on-surface': '#0B1C30',
        'light-surface-variant': '#E4E0F1',
        'light-on-surface-variant': '#464553',
        'light-outline': '#777584',
        'light-outline-variant': '#C8C4D5',
        'light-inverse-surface': '#213145',
        'light-inverse-on-surface': '#EAF1FF',
        'light-inverse-primary': '#C3C0FF',
        'light-match': '#006A61',
        'light-on-match': '#FFFFFF',
        'light-match-container': '#B3FFF3',
        'light-on-match-container': '#003732',
        'light-gap': '#904D00',
        'light-on-gap': '#FFFFFF',
        'light-gap-container': '#FFEDE3',
        'light-on-gap-container': '#4D2600',
        'dark-primary': '#C3C0FF',
        'dark-on-primary': '#231691',
        'dark-primary-container': '#3730A3',
        'dark-on-primary-container': '#E2DFFF',
        'dark-secondary': '#6BD8CB',
        'dark-on-secondary': '#003732',
        'dark-secondary-container': '#005049',
        'dark-on-secondary-container': '#B3FFF3',
        'dark-tertiary': '#FFB77D',
        'dark-on-tertiary': '#4D2600',
        'dark-tertiary-container': '#6E3900',
        'dark-on-tertiary-container': '#FFDCC3',
        'dark-error': '#FFB4AB',
        'dark-on-error': '#690005',
        'dark-error-container': '#93000A',
        'dark-on-error-container': '#FFDAD6',
        'dark-background': '#0B1C30',
        'dark-on-background': '#EAF1FF',
        'dark-surface': '#0B1C30',
        'dark-surface-dim': '#0B1C30',
        'dark-surface-bright': '#213145',
        'dark-surface-container-lowest': '#081526',
        'dark-surface-container-low': '#102238',
        'dark-surface-container': '#162A42',
        'dark-surface-container-high': '#1E344F',
        'dark-surface-container-highest': '#28405E',
        'dark-on-surface': '#EAF1FF',
        'dark-surface-variant': '#464553',
        'dark-on-surface-variant': '#C8C4D5',
        'dark-outline': '#918F9E',
        'dark-outline-variant': '#464553',
        'dark-inverse-surface': '#EAF1FF',
        'dark-inverse-on-surface': '#213145',
        'dark-inverse-primary': '#544FC0',
        'dark-match': '#52DBCB',
        'dark-on-match': '#003732',
        'dark-match-container': '#005049',
        'dark-on-match-container': '#B3FFF3',
        'dark-gap': '#FFB77D',
        'dark-on-gap': '#4D2600',
        'dark-gap-container': '#6E3900',
        'dark-on-gap-container': '#FFDCC3',
      },
      borderRadius: {
        'sm': '6px',
        'DEFAULT': '8px',
        'md': '12px',
        'lg': '16px',
        'full': '9999px',
      },
      spacing: {
        'gutter-xs': '4px',
        'gutter-sm': '8px',
        'gutter-md': '16px',
        'gutter-lg': '24px',
        'gutter-xl': '32px',
        'section': '32px',
        'page-margin': '24px',
      },
      fontFamily: {
        'display': ['"Wix Madefor Display"', 'sans-serif'],
        'headline': ['"Wix Madefor Display"', 'sans-serif'],
        'title': ['"Instrument Sans"', 'sans-serif'],
        'body': ['"Instrument Sans"', 'sans-serif'],
        'label': ['"Instrument Sans"', 'sans-serif'],
        'mono': ['"Red Hat Mono"', 'monospace'],
      },
      fontSize: {
        'display-md': ['36px', { lineHeight: '44px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'display-md-mobile': ['28px', { lineHeight: '34px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg': ['28px', { lineHeight: '36px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg-mobile': ['22px', { lineHeight: '28px', letterSpacing: '-0.2px', fontWeight: '700' }],
        'headline-sm': ['20px', { lineHeight: '28px', letterSpacing: '-0.1px', fontWeight: '600' }],
        'title-md': ['16px', { lineHeight: '24px', letterSpacing: '0px', fontWeight: '600' }],
        'body-md': ['15px', { lineHeight: '22px', letterSpacing: '0px', fontWeight: '400' }],
        'body-sm': ['13px', { lineHeight: '20px', letterSpacing: '0px', fontWeight: '400' }],
        'label-lg': ['14px', { lineHeight: '20px', letterSpacing: '0.1px', fontWeight: '600' }],
        'label-sm': ['12px', { lineHeight: '16px', letterSpacing: '0.2px', fontWeight: '500' }],
        'mono-metric': ['32px', { lineHeight: '38px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'mono-sm': ['12px', { lineHeight: '16px', letterSpacing: '0px', fontWeight: '500' }],
      },
      transitionDuration: {
        'state-change': '120ms',
        'surface-enter': '220ms',
        'surface-exit': '150ms',
      },
      transitionDelay: {
        'state-change': '0ms',
        'surface-enter': '0ms',
        'surface-exit': '0ms',
      },
      transitionTimingFunction: {
        'state-change': 'ease-out',
        'surface-enter': 'cubic-bezier(0.2, 0, 0, 1)',
        'surface-exit': 'cubic-bezier(0.3, 0, 1, 1)',
      },
    },
  },
};
if (typeof module !== 'undefined') module.exports = globalThis.tailwind.config;
</script>
  <link href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@600;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Red+Hat+Mono:wght@500;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=block" rel="stylesheet">
  <style>
    .material-symbols-outlined { display: inline-block; width: 1em; height: 1em; line-height: 1 !important; box-sizing: content-box; overflow: hidden; white-space: nowrap; direction: ltr; vertical-align: middle; }
    [hidden] { display: none !important; }
  </style>
</head>
<body class="bg-light-surface text-light-on-surface font-body antialiased">
  <div class="min-h-[1024px] flex flex-col md:flex-row" data-stitch-vh="min-h-[1024px]===min-h-screen">
    <!-- Sidebar Kiri (Identik) -->
    <aside class="w-full md:w-64 shrink-0 bg-light-surface-container-low border-b md:border-b-0 md:border-r border-light-outline-variant flex flex-col justify-between p-gutter-lg min-h-[1024px]" data-stitch-vh="min-h-[1024px]===min-h-screen">
      <div class="flex flex-col gap-gutter-xl">
        <div class="flex items-center gap-gutter-sm px-gutter-sm">
          <div class="w-9 h-9 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
            <span class="material-symbols-outlined text-headline-sm" aria-hidden="true">search</span>
          </div>
          <div class="flex flex-col">
            <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
            <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">NLP CV Agent</span>
          </div>
        </div>

        <nav aria-label="Navigasi utama" class="flex flex-col gap-gutter-xs">
          <a href="../dashboard-desktop/DashboardRingkasan.html" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container hover:text-light-on-surface transition-colors duration-state-change ease-state-change">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">dashboard</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Ringkasan</span>
          </a>
          <a href="../analisis-cv-desktop/AnalisisCVDesktop.html" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container hover:text-light-on-surface transition-colors duration-state-change ease-state-change">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">document_scanner</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Analisis CV</span>
          </a>
          <a href="#" aria-current="page" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded bg-light-primary text-light-on-primary">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">work_outline</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Jelajahi Role</span>
          </a>
          <a href="../riwayat-analisis-desktop/RiwayatAnalisisDesktop.html" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container hover:text-light-on-surface transition-colors duration-state-change ease-state-change">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">history</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Riwayat</span>
          </a>
        </nav>
      </div>

      <div class="flex flex-col gap-gutter-md pt-gutter-lg border-t border-light-outline-variant">
        <div class="p-gutter-md rounded bg-light-surface-container-lowest border border-light-outline-variant flex items-start gap-gutter-sm">
          <span class="material-symbols-outlined text-light-secondary text-title-md shrink-0" aria-hidden="true">verified_user</span>
          <p class="font-body text-body-sm text-light-on-surface-variant text-pretty" data-design-text-token="body-sm">
            Privasi terjaga: teks CV hanya diproses di sesi ini dan tidak disimpan permanen.
          </p>
        </div>

        <div class="flex items-center gap-gutter-md px-gutter-xs">
          <div class="w-9 h-9 rounded-full bg-light-surface-container-highest text-light-primary flex items-center justify-center shrink-0">
            <span class="font-label text-label-lg" data-design-text-token="label-lg">RP</span>
          </div>
          <div class="flex flex-col min-w-0">
            <span class="font-label text-label-lg text-light-on-surface truncate" data-design-text-token="label-lg">Raka Pratama</span>
            <span class="font-body text-body-sm text-light-on-surface-variant truncate" data-design-text-token="body-sm">Mahasiswa Informatika</span>
          </div>
        </div>
      </div>
    </aside>

    <!-- Konten Utama -->
    <main class="flex-1 p-gutter-lg md:p-gutter-xl">
      <div class="max-w-5xl mx-auto flex flex-col gap-section">
        <header class="flex flex-col md:flex-row md:items-center justify-between gap-gutter-md pb-gutter-lg border-b border-light-outline-variant">
          <div class="flex flex-col gap-gutter-xs max-w-2xl">
            <h1 class="font-headline text-headline-lg text-light-on-surface" data-design-text-token="headline-lg">Jelajahi Role</h1>
            <p class="font-body text-body-md text-light-on-surface-variant text-pretty" data-design-text-token="body-md">
              Lihat daftar skill yang paling sering dicari pada tiap posisi dan bandingkan langsung dengan CV aktif kamu.
            </p>
          </div>
          <span class="px-gutter-md py-gutter-xs rounded-full bg-match-tint text-match-text font-mono text-mono-sm self-start md:self-auto" data-design-text-token="mono-sm">
            CV aktif: CV_Frontend.pdf
          </span>
        </header>

        <!-- Filter & Pencarian -->
        <section class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col md:flex-row md:items-center justify-between gap-gutter-md">
          <div class="flex flex-wrap items-center gap-gutter-sm">
            <button type="button" data-cat="all" aria-pressed="true" class="cat-filter px-gutter-md py-gutter-xs rounded-full bg-light-primary text-light-on-primary font-label text-label-lg">Semua</button>
            <button type="button" data-cat="Frontend" aria-pressed="false" class="cat-filter px-gutter-md py-gutter-xs rounded-full bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface-variant font-label text-label-lg">Frontend</button>
            <button type="button" data-cat="UI/UX" aria-pressed="false" class="cat-filter px-gutter-md py-gutter-xs rounded-full bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface-variant font-label text-label-lg">UI/UX</button>
            <button type="button" data-cat="Data" aria-pressed="false" class="cat-filter px-gutter-md py-gutter-xs rounded-full bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface-variant font-label text-label-lg">Data</button>
          </div>

          <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-gutter-sm">
            <div class="relative flex items-center">
              <span class="material-symbols-outlined text-light-on-surface-variant absolute left-3 pointer-events-none" aria-hidden="true">search</span>
              <input id="role-filter-input" type="search" placeholder="Cari role..." class="pl-10 pr-gutter-md py-gutter-xs rounded bg-light-surface-container-lowest border border-light-outline-variant font-body text-body-md text-light-on-surface">
            </div>
            <select class="px-gutter-md py-gutter-xs rounded bg-light-surface-container-lowest border border-light-outline-variant font-body text-body-md text-light-on-surface">
              <option selected>Mahasiswa / Fresh Graduate</option>
              <option>Magang (Intern)</option>
              <option>Junior (1–2 tahun)</option>
            </select>
          </div>
        </section>

        <!-- Daftar Kartu Role -->
        <section aria-label="Daftar role target" class="grid grid-cols-1 md:grid-cols-2 gap-gutter-lg items-stretch">
          <!-- Role 1: Frontend Developer -->
          <article data-role-card data-category="Frontend" data-title="frontend developer" class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col justify-between gap-gutter-md h-full">
            <div class="flex flex-col gap-gutter-md">
              <header class="flex items-start justify-between gap-gutter-sm">
                <div>
                  <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Frontend Developer</h2>
                  <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Membangun antarmuka web responsif dan interaktif</p>
                </div>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-mono text-mono-sm tabular-nums shrink-0" data-design-text-token="mono-sm">78% cocok</span>
              </header>
              <div class="flex flex-wrap gap-gutter-xs">
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">HTML</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">CSS</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">JavaScript</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">Figma</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">React</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Testing</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Accessibility</span>
              </div>
            </div>
            <footer class="pt-gutter-sm border-t border-light-outline-variant flex items-center justify-between gap-gutter-sm">
              <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">4 cocok · 3 gap</span>
              <a href="../dashboard-desktop/DashboardRingkasan.html" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-xs rounded bg-light-primary text-light-on-primary hover:bg-light-primary-container font-label text-label-lg">
                <span data-design-text-token="label-lg">Lihat hasil CV</span>
              </a>
            </footer>
          </article>

          <!-- Role 2: UI/UX Designer -->
          <article data-role-card data-category="UI/UX" data-title="ui/ux designer" class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col justify-between gap-gutter-md h-full">
            <div class="flex flex-col gap-gutter-md">
              <header class="flex items-start justify-between gap-gutter-sm">
                <div>
                  <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">UI/UX Designer</h2>
                  <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Merancang alur pengguna, wireframe, dan prototipe UI</p>
                </div>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-mono text-mono-sm tabular-nums shrink-0" data-design-text-token="mono-sm">71% cocok</span>
              </header>
              <div class="flex flex-wrap gap-gutter-xs">
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">Figma</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">HTML</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">CSS</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">User Research</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Usability Testing</span>
              </div>
            </div>
            <footer class="pt-gutter-sm border-t border-light-outline-variant flex items-center justify-between gap-gutter-sm">
              <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">3 cocok · 2 gap</span>
              <a href="../analisis-cv-desktop/AnalisisCVDesktop.html" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-xs rounded bg-light-surface-container-low text-light-primary border border-light-outline-variant hover:bg-light-surface-container font-label text-label-lg">
                <span data-design-text-token="label-lg">Bandingkan dengan CV</span>
              </a>
            </footer>
          </article>

          <!-- Role 3: Product Engineer Intern -->
          <article data-role-card data-category="Frontend" data-title="product engineer intern" class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col justify-between gap-gutter-md h-full">
            <div class="flex flex-col gap-gutter-md">
              <header class="flex items-start justify-between gap-gutter-sm">
                <div>
                  <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Product Engineer Intern</h2>
                  <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Kolaborasi fitur web dasar bersama tim produk</p>
                </div>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-mono text-mono-sm tabular-nums shrink-0" data-design-text-token="mono-sm">65% cocok</span>
              </header>
              <div class="flex flex-wrap gap-gutter-xs">
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">HTML</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">CSS</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">JavaScript</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Git</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">REST API</span>
              </div>
            </div>
            <footer class="pt-gutter-sm border-t border-light-outline-variant flex items-center justify-between gap-gutter-sm">
              <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">3 cocok · 2 gap</span>
              <a href="../analisis-cv-desktop/AnalisisCVDesktop.html" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-xs rounded bg-light-surface-container-low text-light-primary border border-light-outline-variant hover:bg-light-surface-container font-label text-label-lg">
                <span data-design-text-token="label-lg">Bandingkan dengan CV</span>
              </a>
            </footer>
          </article>

          <!-- Role 4: Data Analyst -->
          <article data-role-card data-category="Data" data-title="data analyst" class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col justify-between gap-gutter-md h-full">
            <div class="flex flex-col gap-gutter-md">
              <header class="flex items-start justify-between gap-gutter-sm">
                <div>
                  <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Data Analyst</h2>
                  <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Mengolah data mentah menjadi insight yang mudah dibaca</p>
                </div>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-mono text-mono-sm tabular-nums shrink-0" data-design-text-token="mono-sm">42% cocok</span>
              </header>
              <div class="flex flex-wrap gap-gutter-xs">
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">SQL</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Python Pandas</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Visualisasi Data</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Statistika Dasar</span>
              </div>
            </div>
            <footer class="pt-gutter-sm border-t border-light-outline-variant flex items-center justify-between gap-gutter-sm">
              <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">1 cocok · 4 gap</span>
              <a href="../analisis-cv-desktop/AnalisisCVDesktop.html" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-xs rounded bg-light-surface-container-low text-light-primary border border-light-outline-variant hover:bg-light-surface-container font-label text-label-lg">
                <span data-design-text-token="label-lg">Bandingkan dengan CV</span>
              </a>
            </footer>
          </article>
        </section>
      </div>
    </main>
  </div>

  <script>
    (function () {
      const catBtns = document.querySelectorAll('.cat-filter');
      const cards = document.querySelectorAll('[data-role-card]');
      const searchInput = document.getElementById('role-filter-input');
      let currentCat = 'all';

      function applyFilter() {
        const q = searchInput.value.trim().toLowerCase();
        cards.forEach(function (card) {
          const catMatch = currentCat === 'all' || card.getAttribute('data-category') === currentCat;
          const titleMatch = !q || card.getAttribute('data-title').includes(q);
          card.hidden = !(catMatch && titleMatch);
        });
      }

      catBtns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          currentCat = btn.getAttribute('data-cat');
          catBtns.forEach(function (b) {
            const active = b === btn;
            b.setAttribute('aria-pressed', active ? 'true' : 'false');
            b.classList.toggle('bg-light-primary', active);
            b.classList.toggle('text-light-on-primary', active);
            b.classList.toggle('bg-light-surface-container-lowest', !active);
            b.classList.toggle('border', !active);
            b.classList.toggle('border-light-outline-variant', !active);
            b.classList.toggle('text-light-on-surface-variant', !active);
          });
          applyFilter();
        });
      });

      searchInput.addEventListener('input', applyFilter);
    })();
  </script>


</body></html>

<!-- Lowongin — Riwayat Analisis (Desktop) -->
<!DOCTYPE html><html lang="id"><head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lowongin — Riwayat Analisis</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
  <script id="tailwind-config">/** @type {import('tailwindcss').Config} */
globalThis.tailwind = globalThis.tailwind || {};
globalThis.tailwind.config = {
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        'match-tint': '#E6F7F5',
        'match-text': '#005049',
        'gap-tint': '#FFF4E8',
        'gap-text': '#6E3900',
        'light-primary': '#1F108E',
        'light-on-primary': '#FFFFFF',
        'light-primary-container': '#3730A3',
        'light-on-primary-container': '#E2DFFF',
        'light-secondary': '#006A61',
        'light-on-secondary': '#FFFFFF',
        'light-secondary-container': '#B3FFF3',
        'light-on-secondary-container': '#003732',
        'light-tertiary': '#904D00',
        'light-on-tertiary': '#FFFFFF',
        'light-tertiary-container': '#FFEDE3',
        'light-on-tertiary-container': '#4D2600',
        'light-error': '#BA1A1A',
        'light-on-error': '#FFFFFF',
        'light-error-container': '#FFEDEA',
        'light-on-error-container': '#93000A',
        'light-background': '#F8F9FF',
        'light-on-background': '#0B1C30',
        'light-surface': '#F8F9FF',
        'light-surface-dim': '#E5EEFF',
        'light-surface-bright': '#FFFFFF',
        'light-surface-container-lowest': '#FFFFFF',
        'light-surface-container-low': '#F3F6FC',
        'light-surface-container': '#EBF0FA',
        'light-surface-container-high': '#E2E8F5',
        'light-surface-container-highest': '#D3E4FE',
        'light-on-surface': '#0B1C30',
        'light-surface-variant': '#E4E0F1',
        'light-on-surface-variant': '#464553',
        'light-outline': '#777584',
        'light-outline-variant': '#C8C4D5',
        'light-inverse-surface': '#213145',
        'light-inverse-on-surface': '#EAF1FF',
        'light-inverse-primary': '#C3C0FF',
        'light-match': '#006A61',
        'light-on-match': '#FFFFFF',
        'light-match-container': '#B3FFF3',
        'light-on-match-container': '#003732',
        'light-gap': '#904D00',
        'light-on-gap': '#FFFFFF',
        'light-gap-container': '#FFEDE3',
        'light-on-gap-container': '#4D2600',
        'dark-primary': '#C3C0FF',
        'dark-on-primary': '#231691',
        'dark-primary-container': '#3730A3',
        'dark-on-primary-container': '#E2DFFF',
        'dark-secondary': '#6BD8CB',
        'dark-on-secondary': '#003732',
        'dark-secondary-container': '#005049',
        'dark-on-secondary-container': '#B3FFF3',
        'dark-tertiary': '#FFB77D',
        'dark-on-tertiary': '#4D2600',
        'dark-tertiary-container': '#6E3900',
        'dark-on-tertiary-container': '#FFDCC3',
        'dark-error': '#FFB4AB',
        'dark-on-error': '#690005',
        'dark-error-container': '#93000A',
        'dark-on-error-container': '#FFDAD6',
        'dark-background': '#0B1C30',
        'dark-on-background': '#EAF1FF',
        'dark-surface': '#0B1C30',
        'dark-surface-dim': '#0B1C30',
        'dark-surface-bright': '#213145',
        'dark-surface-container-lowest': '#081526',
        'dark-surface-container-low': '#102238',
        'dark-surface-container': '#162A42',
        'dark-surface-container-high': '#1E344F',
        'dark-surface-container-highest': '#28405E',
        'dark-on-surface': '#EAF1FF',
        'dark-surface-variant': '#464553',
        'dark-on-surface-variant': '#C8C4D5',
        'dark-outline': '#918F9E',
        'dark-outline-variant': '#464553',
        'dark-inverse-surface': '#EAF1FF',
        'dark-inverse-on-surface': '#213145',
        'dark-inverse-primary': '#544FC0',
        'dark-match': '#52DBCB',
        'dark-on-match': '#003732',
        'dark-match-container': '#005049',
        'dark-on-match-container': '#B3FFF3',
        'dark-gap': '#FFB77D',
        'dark-on-gap': '#4D2600',
        'dark-gap-container': '#6E3900',
        'dark-on-gap-container': '#FFDCC3',
      },
      borderRadius: {
        'sm': '6px',
        'DEFAULT': '8px',
        'md': '12px',
        'lg': '16px',
        'full': '9999px',
      },
      spacing: {
        'gutter-xs': '4px',
        'gutter-sm': '8px',
        'gutter-md': '16px',
        'gutter-lg': '24px',
        'gutter-xl': '32px',
        'section': '32px',
        'page-margin': '24px',
      },
      fontFamily: {
        'display': ['"Wix Madefor Display"', 'sans-serif'],
        'headline': ['"Wix Madefor Display"', 'sans-serif'],
        'title': ['"Instrument Sans"', 'sans-serif'],
        'body': ['"Instrument Sans"', 'sans-serif'],
        'label': ['"Instrument Sans"', 'sans-serif'],
        'mono': ['"Red Hat Mono"', 'monospace'],
      },
      fontSize: {
        'display-md': ['36px', { lineHeight: '44px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'display-md-mobile': ['28px', { lineHeight: '34px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg': ['28px', { lineHeight: '36px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg-mobile': ['22px', { lineHeight: '28px', letterSpacing: '-0.2px', fontWeight: '700' }],
        'headline-sm': ['20px', { lineHeight: '28px', letterSpacing: '-0.1px', fontWeight: '600' }],
        'title-md': ['16px', { lineHeight: '24px', letterSpacing: '0px', fontWeight: '600' }],
        'body-md': ['15px', { lineHeight: '22px', letterSpacing: '0px', fontWeight: '400' }],
        'body-sm': ['13px', { lineHeight: '20px', letterSpacing: '0px', fontWeight: '400' }],
        'label-lg': ['14px', { lineHeight: '20px', letterSpacing: '0.1px', fontWeight: '600' }],
        'label-sm': ['12px', { lineHeight: '16px', letterSpacing: '0.2px', fontWeight: '500' }],
        'mono-metric': ['32px', { lineHeight: '38px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'mono-sm': ['12px', { lineHeight: '16px', letterSpacing: '0px', fontWeight: '500' }],
      },
      transitionDuration: {
        'state-change': '120ms',
        'surface-enter': '220ms',
        'surface-exit': '150ms',
      },
      transitionDelay: {
        'state-change': '0ms',
        'surface-enter': '0ms',
        'surface-exit': '0ms',
      },
      transitionTimingFunction: {
        'state-change': 'ease-out',
        'surface-enter': 'cubic-bezier(0.2, 0, 0, 1)',
        'surface-exit': 'cubic-bezier(0.3, 0, 1, 1)',
      },
    },
  },
};
if (typeof module !== 'undefined') module.exports = globalThis.tailwind.config;
</script>
  <link href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@600;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Red+Hat+Mono:wght@500;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=block" rel="stylesheet">
  <style>
    .material-symbols-outlined { display: inline-block; width: 1em; height: 1em; line-height: 1 !important; box-sizing: content-box; overflow: hidden; white-space: nowrap; direction: ltr; vertical-align: middle; }
    [hidden] { display: none !important; }
  </style>
</head>
<body class="bg-light-surface text-light-on-surface font-body antialiased">
  <div class="min-h-[1024px] flex flex-col md:flex-row" data-stitch-vh="min-h-[1024px]===min-h-screen">
    <!-- Sidebar Kiri (Identik) -->
    <aside class="w-full md:w-64 shrink-0 bg-light-surface-container-low border-b md:border-b-0 md:border-r border-light-outline-variant flex flex-col justify-between p-gutter-lg min-h-[1024px]" data-stitch-vh="min-h-[1024px]===min-h-screen">
      <div class="flex flex-col gap-gutter-xl">
        <div class="flex items-center gap-gutter-sm px-gutter-sm">
          <div class="w-9 h-9 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
            <span class="material-symbols-outlined text-headline-sm" aria-hidden="true">search</span>
          </div>
          <div class="flex flex-col">
            <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
            <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">NLP CV Agent</span>
          </div>
        </div>

        <nav aria-label="Navigasi utama" class="flex flex-col gap-gutter-xs">
          <a href="../dashboard-desktop/DashboardRingkasan.html" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container hover:text-light-on-surface transition-colors duration-state-change ease-state-change">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">dashboard</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Ringkasan</span>
          </a>
          <a href="../analisis-cv-desktop/AnalisisCVDesktop.html" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container hover:text-light-on-surface transition-colors duration-state-change ease-state-change">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">document_scanner</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Analisis CV</span>
          </a>
          <a href="../jelajahi-role-desktop/JelajahiRoleDesktop.html" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container hover:text-light-on-surface transition-colors duration-state-change ease-state-change">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">work_outline</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Jelajahi Role</span>
          </a>
          <a href="#" aria-current="page" class="flex items-center gap-gutter-md px-gutter-md py-gutter-sm rounded bg-light-primary text-light-on-primary">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">history</span>
            <span class="font-label text-label-lg" data-design-text-token="label-lg">Riwayat</span>
          </a>
        </nav>
      </div>

      <div class="flex flex-col gap-gutter-md pt-gutter-lg border-t border-light-outline-variant">
        <div class="p-gutter-md rounded bg-light-surface-container-lowest border border-light-outline-variant flex items-start gap-gutter-sm">
          <span class="material-symbols-outlined text-light-secondary text-title-md shrink-0" aria-hidden="true">verified_user</span>
          <p class="font-body text-body-sm text-light-on-surface-variant text-pretty" data-design-text-token="body-sm">
            Privasi terjaga: teks CV hanya diproses di sesi ini dan tidak disimpan permanen.
          </p>
        </div>

        <div class="flex items-center gap-gutter-md px-gutter-xs">
          <div class="w-9 h-9 rounded-full bg-light-surface-container-highest text-light-primary flex items-center justify-center shrink-0">
            <span class="font-label text-label-lg" data-design-text-token="label-lg">RP</span>
          </div>
          <div class="flex flex-col min-w-0">
            <span class="font-label text-label-lg text-light-on-surface truncate" data-design-text-token="label-lg">Raka Pratama</span>
            <span class="font-body text-body-sm text-light-on-surface-variant truncate" data-design-text-token="body-sm">Mahasiswa Informatika</span>
          </div>
        </div>
      </div>
    </aside>

    <!-- Konten Utama -->
    <main class="flex-1 p-gutter-lg md:p-gutter-xl">
      <div class="max-w-5xl mx-auto flex flex-col gap-section">
        <header class="flex flex-col md:flex-row md:items-center justify-between gap-gutter-md pb-gutter-lg border-b border-light-outline-variant">
          <div class="flex flex-col gap-gutter-xs max-w-2xl">
            <h1 class="font-headline text-headline-lg text-light-on-surface" data-design-text-token="headline-lg">Riwayat Analisis</h1>
            <p class="font-body text-body-md text-light-on-surface-variant text-pretty" data-design-text-token="body-md">
              Catatan analisis selama sesi Streamlit aktif. Kamu dapat menghapus satu per satu atau membersihkan semua riwayat.
            </p>
          </div>
          <button id="btn-clear-all" type="button" class="inline-flex items-center justify-center gap-gutter-sm px-gutter-md py-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant text-light-error hover:bg-light-error-container font-label text-label-lg shrink-0">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">delete_sweep</span>
            <span data-design-text-token="label-lg">Hapus semua riwayat</span>
          </button>
        </header>

        <!-- Metrik Ringkas (st.metric) -->
        <section class="grid grid-cols-1 sm:grid-cols-3 gap-gutter-lg">
          <div class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-xs">
            <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">Total analisis sesi ini</span>
            <span id="metric-count" class="font-mono text-mono-metric text-light-on-surface tabular-nums" data-design-text-token="mono-metric">3</span>
          </div>
          <div class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-xs">
            <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">Skor kecocokan tertinggi</span>
            <span class="font-mono text-mono-metric text-match-text tabular-nums" data-design-text-token="mono-metric">78%</span>
          </div>
          <div class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-xs">
            <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">Berkas CV terakhir</span>
            <span class="font-mono text-title-md text-light-on-surface truncate" data-design-text-token="title-md">CV_Frontend.pdf</span>
          </div>
        </section>

        <!-- State Kosong Riwayat -->
        <section id="history-empty" hidden class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-xl text-center flex flex-col items-center gap-gutter-md shadow-sm">
          <span class="material-symbols-outlined text-headline-lg text-light-on-surface-variant" aria-hidden="true">history_toggle_off</span>
          <div class="flex flex-col gap-gutter-xs">
            <h2 class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Riwayat sesi sudah bersih</h2>
            <p class="font-body text-body-md text-light-on-surface-variant" data-design-text-token="body-md">Mulai analisis CV baru dari Ringkasan untuk mencatat hasil perbandinganmu.</p>
          </div>
          <a href="../dashboard-desktop/DashboardRingkasan.html" class="px-gutter-lg py-gutter-sm rounded bg-light-primary text-light-on-primary font-label text-label-lg">Kembali ke Ringkasan</a>
        </section>

        <!-- Daftar Riwayat -->
        <section id="history-list" class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-lg shadow-sm flex flex-col gap-gutter-md">
          <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Daftar sesi analisis</h2>
          <div class="flex flex-col divide-y divide-light-outline-variant">
            <div data-history-item class="py-gutter-md flex flex-col md:flex-row md:items-center justify-between gap-gutter-md">
              <div class="flex flex-col gap-gutter-xs">
                <div class="flex flex-wrap items-center gap-gutter-sm">
                  <span class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Frontend Developer</span>
                  <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-mono text-mono-sm tabular-nums">78% · Cukup cocok</span>
                </div>
                <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
                  CV_Frontend.pdf · Cocok: HTML, CSS, JavaScript, Figma · Gap: React, Testing, Accessibility
                </span>
              </div>
              <div class="flex items-center gap-gutter-sm shrink-0">
                <a href="../dashboard-desktop/DashboardRingkasan.html" class="px-gutter-md py-gutter-xs rounded bg-light-surface-container-low border border-light-outline-variant text-light-primary font-label text-label-lg">Buka hasil</a>
                <button type="button" aria-label="Hapus riwayat Frontend Developer" class="btn-delete-row p-gutter-xs rounded text-light-on-surface-variant hover:text-light-error">
                  <span class="material-symbols-outlined text-title-md" aria-hidden="true">delete</span>
                </button>
              </div>
            </div>

            <div data-history-item class="py-gutter-md flex flex-col md:flex-row md:items-center justify-between gap-gutter-md">
              <div class="flex flex-col gap-gutter-xs">
                <div class="flex flex-wrap items-center gap-gutter-sm">
                  <span class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">UI/UX Designer</span>
                  <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-mono text-mono-sm tabular-nums">71% · Cukup cocok</span>
                </div>
                <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
                  CV_Frontend.pdf · Cocok: Figma, HTML, CSS · Gap: User Research, Usability Testing
                </span>
              </div>
              <div class="flex items-center gap-gutter-sm shrink-0">
                <a href="../analisis-cv-desktop/AnalisisCVDesktop.html" class="px-gutter-md py-gutter-xs rounded bg-light-surface-container-low border border-light-outline-variant text-light-primary font-label text-label-lg">Buka hasil</a>
                <button type="button" aria-label="Hapus riwayat UI/UX Designer" class="btn-delete-row p-gutter-xs rounded text-light-on-surface-variant hover:text-light-error">
                  <span class="material-symbols-outlined text-title-md" aria-hidden="true">delete</span>
                </button>
              </div>
            </div>

            <div data-history-item class="py-gutter-md flex flex-col md:flex-row md:items-center justify-between gap-gutter-md">
              <div class="flex flex-col gap-gutter-xs">
                <div class="flex flex-wrap items-center gap-gutter-sm">
                  <span class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Data Analyst</span>
                  <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-mono text-mono-sm tabular-nums">42% · Perlu persiapan</span>
                </div>
                <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
                  CV_Frontend.pdf · Gap utama: SQL, Python Pandas, Visualisasi Data
                </span>
              </div>
              <div class="flex items-center gap-gutter-sm shrink-0">
                <a href="../analisis-cv-desktop/AnalisisCVDesktop.html" class="px-gutter-md py-gutter-xs rounded bg-light-surface-container-low border border-light-outline-variant text-light-primary font-label text-label-lg">Buka hasil</a>
                <button type="button" aria-label="Hapus riwayat Data Analyst" class="btn-delete-row p-gutter-xs rounded text-light-on-surface-variant hover:text-light-error">
                  <span class="material-symbols-outlined text-title-md" aria-hidden="true">delete</span>
                </button>
              </div>
            </div>
          </div>
        </section>
      </div>
    </main>
  </div>

  <script>
    (function () {
      const clearBtn = document.getElementById('btn-clear-all');
      const listSection = document.getElementById('history-list');
      const emptySection = document.getElementById('history-empty');
      const metricCount = document.getElementById('metric-count');

      function updateCount() {
        const remaining = document.querySelectorAll('[data-history-item]:not([hidden])').length;
        metricCount.textContent = String(remaining);
        if (remaining === 0) {
          listSection.hidden = true;
          emptySection.hidden = false;
        }
      }

      document.querySelectorAll('.btn-delete-row').forEach(function (btn) {
        btn.addEventListener('click', function () {
          const item = btn.closest('[data-history-item]');
          if (item) {
            item.hidden = true;
            updateCount();
          }
        });
      });

      clearBtn.addEventListener('click', function () {
        document.querySelectorAll('[data-history-item]').forEach(function (item) {
          item.hidden = true;
        });
        updateCount();
      });
    })();
  </script>


</body></html>

<!-- Lowongin — Jelajahi Role (Mobile) -->
<!DOCTYPE html><html lang="id"><head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lowongin — Jelajahi Role Mobile</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
  <script id="tailwind-config">/** @type {import('tailwindcss').Config} */
globalThis.tailwind = globalThis.tailwind || {};
globalThis.tailwind.config = {
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        'match-tint': '#E6F7F5',
        'match-text': '#005049',
        'gap-tint': '#FFF4E8',
        'gap-text': '#6E3900',
        'light-primary': '#1F108E',
        'light-on-primary': '#FFFFFF',
        'light-primary-container': '#3730A3',
        'light-on-primary-container': '#E2DFFF',
        'light-secondary': '#006A61',
        'light-on-secondary': '#FFFFFF',
        'light-secondary-container': '#B3FFF3',
        'light-on-secondary-container': '#003732',
        'light-tertiary': '#904D00',
        'light-on-tertiary': '#FFFFFF',
        'light-tertiary-container': '#FFEDE3',
        'light-on-tertiary-container': '#4D2600',
        'light-error': '#BA1A1A',
        'light-on-error': '#FFFFFF',
        'light-error-container': '#FFEDEA',
        'light-on-error-container': '#93000A',
        'light-background': '#F8F9FF',
        'light-on-background': '#0B1C30',
        'light-surface': '#F8F9FF',
        'light-surface-dim': '#E5EEFF',
        'light-surface-bright': '#FFFFFF',
        'light-surface-container-lowest': '#FFFFFF',
        'light-surface-container-low': '#F3F6FC',
        'light-surface-container': '#EBF0FA',
        'light-surface-container-high': '#E2E8F5',
        'light-surface-container-highest': '#D3E4FE',
        'light-on-surface': '#0B1C30',
        'light-surface-variant': '#E4E0F1',
        'light-on-surface-variant': '#464553',
        'light-outline': '#777584',
        'light-outline-variant': '#C8C4D5',
        'light-inverse-surface': '#213145',
        'light-inverse-on-surface': '#EAF1FF',
        'light-inverse-primary': '#C3C0FF',
        'light-match': '#006A61',
        'light-on-match': '#FFFFFF',
        'light-match-container': '#B3FFF3',
        'light-on-match-container': '#003732',
        'light-gap': '#904D00',
        'light-on-gap': '#FFFFFF',
        'light-gap-container': '#FFEDE3',
        'light-on-gap-container': '#4D2600',
        'dark-primary': '#C3C0FF',
        'dark-on-primary': '#231691',
        'dark-primary-container': '#3730A3',
        'dark-on-primary-container': '#E2DFFF',
        'dark-secondary': '#6BD8CB',
        'dark-on-secondary': '#003732',
        'dark-secondary-container': '#005049',
        'dark-on-secondary-container': '#B3FFF3',
        'dark-tertiary': '#FFB77D',
        'dark-on-tertiary': '#4D2600',
        'dark-tertiary-container': '#6E3900',
        'dark-on-tertiary-container': '#FFDCC3',
        'dark-error': '#FFB4AB',
        'dark-on-error': '#690005',
        'dark-error-container': '#93000A',
        'dark-on-error-container': '#FFDAD6',
        'dark-background': '#0B1C30',
        'dark-on-background': '#EAF1FF',
        'dark-surface': '#0B1C30',
        'dark-surface-dim': '#0B1C30',
        'dark-surface-bright': '#213145',
        'dark-surface-container-lowest': '#081526',
        'dark-surface-container-low': '#102238',
        'dark-surface-container': '#162A42',
        'dark-surface-container-high': '#1E344F',
        'dark-surface-container-highest': '#28405E',
        'dark-on-surface': '#EAF1FF',
        'dark-surface-variant': '#464553',
        'dark-on-surface-variant': '#C8C4D5',
        'dark-outline': '#918F9E',
        'dark-outline-variant': '#464553',
        'dark-inverse-surface': '#EAF1FF',
        'dark-inverse-on-surface': '#213145',
        'dark-inverse-primary': '#544FC0',
        'dark-match': '#52DBCB',
        'dark-on-match': '#003732',
        'dark-match-container': '#005049',
        'dark-on-match-container': '#B3FFF3',
        'dark-gap': '#FFB77D',
        'dark-on-gap': '#4D2600',
        'dark-gap-container': '#6E3900',
        'dark-on-gap-container': '#FFDCC3',
      },
      borderRadius: {
        'sm': '6px',
        'DEFAULT': '8px',
        'md': '12px',
        'lg': '16px',
        'full': '9999px',
      },
      spacing: {
        'gutter-xs': '4px',
        'gutter-sm': '8px',
        'gutter-md': '16px',
        'gutter-lg': '24px',
        'gutter-xl': '32px',
        'section': '32px',
        'page-margin': '24px',
      },
      fontFamily: {
        'display': ['"Wix Madefor Display"', 'sans-serif'],
        'headline': ['"Wix Madefor Display"', 'sans-serif'],
        'title': ['"Instrument Sans"', 'sans-serif'],
        'body': ['"Instrument Sans"', 'sans-serif'],
        'label': ['"Instrument Sans"', 'sans-serif'],
        'mono': ['"Red Hat Mono"', 'monospace'],
      },
      fontSize: {
        'display-md': ['36px', { lineHeight: '44px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'display-md-mobile': ['28px', { lineHeight: '34px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg': ['28px', { lineHeight: '36px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg-mobile': ['22px', { lineHeight: '28px', letterSpacing: '-0.2px', fontWeight: '700' }],
        'headline-sm': ['20px', { lineHeight: '28px', letterSpacing: '-0.1px', fontWeight: '600' }],
        'title-md': ['16px', { lineHeight: '24px', letterSpacing: '0px', fontWeight: '600' }],
        'body-md': ['15px', { lineHeight: '22px', letterSpacing: '0px', fontWeight: '400' }],
        'body-sm': ['13px', { lineHeight: '20px', letterSpacing: '0px', fontWeight: '400' }],
        'label-lg': ['14px', { lineHeight: '20px', letterSpacing: '0.1px', fontWeight: '600' }],
        'label-sm': ['12px', { lineHeight: '16px', letterSpacing: '0.2px', fontWeight: '500' }],
        'mono-metric': ['32px', { lineHeight: '38px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'mono-sm': ['12px', { lineHeight: '16px', letterSpacing: '0px', fontWeight: '500' }],
      },
      transitionDuration: {
        'state-change': '120ms',
        'surface-enter': '220ms',
        'surface-exit': '150ms',
      },
      transitionDelay: {
        'state-change': '0ms',
        'surface-enter': '0ms',
        'surface-exit': '0ms',
      },
      transitionTimingFunction: {
        'state-change': 'ease-out',
        'surface-enter': 'cubic-bezier(0.2, 0, 0, 1)',
        'surface-exit': 'cubic-bezier(0.3, 0, 1, 1)',
      },
    },
  },
};
if (typeof module !== 'undefined') module.exports = globalThis.tailwind.config;
</script>
  <link href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@600;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Red+Hat+Mono:wght@500;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=block" rel="stylesheet">
  <style>
    .material-symbols-outlined { display: inline-block; width: 1em; height: 1em; line-height: 1 !important; box-sizing: content-box; overflow: hidden; white-space: nowrap; direction: ltr; vertical-align: middle; }
    [hidden] { display: none !important; }
  </style>
</head>
<body class="bg-light-surface text-light-on-surface font-body antialiased">
  <div class="min-h-[884px] flex flex-col" data-stitch-vh="min-h-[884px]===min-h-screen">
    <!-- Top Bar Ringkas Mobile (Hamburger Sidebar ala Streamlit) -->
    <header class="sticky top-0 z-20 bg-light-surface-container-lowest border-b border-light-outline-variant px-gutter-md py-gutter-sm flex items-center justify-between gap-gutter-sm">
      <div class="flex items-center gap-gutter-sm">
        <button id="btn-open-sidebar" type="button" aria-label="Buka menu navigasi" aria-controls="mobile-sidebar" aria-expanded="false" class="w-9 h-9 rounded flex items-center justify-center text-light-on-surface hover:bg-light-surface-container-low">
          <span class="material-symbols-outlined text-headline-sm" aria-hidden="true">menu</span>
        </button>
        <div class="w-8 h-8 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
          <span class="material-symbols-outlined text-title-md" aria-hidden="true">search</span>
        </div>
        <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
      </div>
      <span class="font-mono text-mono-sm text-match-text bg-match-tint px-gutter-sm py-gutter-xs rounded-full" data-design-text-token="mono-sm">CV_Frontend.pdf</span>
    </header>

    <!-- Slide-over Sidebar Drawer (Streamlit Native Pattern) -->
    <div id="mobile-sidebar-backdrop" hidden class="fixed inset-0 z-40 bg-light-on-surface/40"></div>
    <aside id="mobile-sidebar" hidden aria-label="Navigasi utama" class="fixed inset-y-0 left-0 z-50 w-72 max-w-[85vw] bg-light-surface-container-low border-r border-light-outline-variant p-gutter-md flex flex-col justify-between gap-gutter-lg shadow-lg">
      <div class="flex flex-col gap-gutter-lg">
        <div class="flex items-center justify-between gap-gutter-sm">
          <div class="flex items-center gap-gutter-sm">
            <div class="w-9 h-9 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-title-md" aria-hidden="true">search</span>
            </div>
            <div class="flex flex-col">
              <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
              <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">NLP CV Agent</span>
            </div>
          </div>
          <button id="btn-close-sidebar" type="button" aria-label="Tutup menu navigasi" class="w-8 h-8 rounded flex items-center justify-center text-light-on-surface-variant hover:bg-light-surface-container">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">close</span>
          </button>
        </div>

        <nav class="flex flex-col gap-gutter-xs">
          <a href="../dashboard-mobile/DashboardMobile.html" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">dashboard</span>
            <span data-design-text-token="label-lg">Ringkasan</span>
          </a>
          <a href="../analisis-cv-mobile/AnalisisCVMobile.html" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">document_scanner</span>
            <span data-design-text-token="label-lg">Analisis CV</span>
          </a>
          <a href="#" aria-current="page" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded bg-light-surface-container-highest text-light-primary font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">work_outline</span>
            <span data-design-text-token="label-lg">Jelajahi Role</span>
          </a>
          <a href="../riwayat-analisis-mobile/RiwayatAnalisisMobile.html" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">history</span>
            <span data-design-text-token="label-lg">Riwayat</span>
          </a>
        </nav>
      </div>

      <div class="flex flex-col gap-gutter-md pt-gutter-md border-t border-light-outline-variant">
        <div class="flex items-start gap-gutter-sm p-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant">
          <span class="material-symbols-outlined text-light-secondary text-title-md shrink-0" aria-hidden="true">verified_user</span>
          <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
            CV diproses di sesi aktif dan tidak disimpan permanen.
          </p>
        </div>
        <div class="flex items-center gap-gutter-sm px-gutter-xs">
          <div class="w-9 h-9 rounded-full bg-light-primary text-light-on-primary flex items-center justify-center font-label text-label-sm shrink-0">RP</div>
          <div class="flex flex-col min-w-0">
            <span class="font-label text-label-lg text-light-on-surface truncate" data-design-text-token="label-lg">Raka Pratama</span>
            <span class="font-body text-body-sm text-light-on-surface-variant truncate" data-design-text-token="body-sm">Mahasiswa Informatika</span>
          </div>
        </div>
      </div>
    </aside>

    <main class="flex-1 p-gutter-md flex flex-col gap-gutter-md">
      <div class="flex flex-col gap-gutter-xs">
        <h1 class="font-headline text-headline-lg-mobile text-light-on-surface" data-design-text-token="headline-lg-mobile">Jelajahi Role</h1>
        <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
          Lihat skill yang dibutuhkan tiap role dan cek kecocokannya.
        </p>
      </div>

      <!-- Filter Chip -->
      <div class="flex flex-wrap gap-gutter-xs">
        <button type="button" aria-pressed="true" class="px-gutter-md py-gutter-xs rounded-full bg-light-primary text-light-on-primary font-label text-label-sm">Semua</button>
        <button type="button" aria-pressed="false" class="px-gutter-md py-gutter-xs rounded-full bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface-variant font-label text-label-sm">Frontend</button>
        <button type="button" aria-pressed="false" class="px-gutter-md py-gutter-xs rounded-full bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface-variant font-label text-label-sm">UI/UX</button>
        <button type="button" aria-pressed="false" class="px-gutter-md py-gutter-xs rounded-full bg-light-surface-container-lowest border border-light-outline-variant text-light-on-surface-variant font-label text-label-sm">Data</button>
      </div>

      <!-- Kartu Role Satu Kolom -->
      <article class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
        <div class="flex items-center justify-between gap-gutter-sm">
          <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Frontend Developer</h2>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-mono text-mono-sm tabular-nums">78%</span>
        </div>
        <div class="flex flex-wrap gap-gutter-xs">
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">HTML</span>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">CSS</span>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">JavaScript</span>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">React</span>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Testing</span>
        </div>
        <a href="../dashboard-mobile/DashboardMobile.html" class="w-full text-center py-gutter-xs rounded bg-light-primary text-light-on-primary font-label text-label-lg">Lihat hasil CV</a>
      </article>

      <article class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
        <div class="flex items-center justify-between gap-gutter-sm">
          <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">UI/UX Designer</h2>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-mono text-mono-sm tabular-nums">71%</span>
        </div>
        <div class="flex flex-wrap gap-gutter-xs">
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">Figma</span>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">HTML</span>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">User Research</span>
        </div>
        <a href="../analisis-cv-mobile/AnalisisCVMobile.html" class="w-full text-center py-gutter-xs rounded bg-light-surface-container-low border border-light-outline-variant text-light-primary font-label text-label-lg">Bandingkan dengan CV</a>
      </article>

      <article class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
        <div class="flex items-center justify-between gap-gutter-sm">
          <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Data Analyst</h2>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-mono text-mono-sm tabular-nums">42%</span>
        </div>
        <div class="flex flex-wrap gap-gutter-xs">
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">SQL</span>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Python Pandas</span>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Visualisasi</span>
        </div>
        <a href="../analisis-cv-mobile/AnalisisCVMobile.html" class="w-full text-center py-gutter-xs rounded bg-light-surface-container-low border border-light-outline-variant text-light-primary font-label text-label-lg">Bandingkan dengan CV</a>
      </article>
    </main>

  </div>

  <script>
    (function () {
      const openBtn = document.getElementById('btn-open-sidebar');
      const closeBtn = document.getElementById('btn-close-sidebar');
      const sidebar = document.getElementById('mobile-sidebar');
      const backdrop = document.getElementById('mobile-sidebar-backdrop');
      if (!openBtn || !closeBtn || !sidebar || !backdrop) return;
      function toggleSidebar(open) {
        sidebar.hidden = !open;
        backdrop.hidden = !open;
        openBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      }
      openBtn.addEventListener('click', function () { toggleSidebar(true); });
      closeBtn.addEventListener('click', function () { toggleSidebar(false); });
      backdrop.addEventListener('click', function () { toggleSidebar(false); });
    })();
  </script>


</body></html>

<!-- Lowongin — Jelajahi Role & Riwayat (Mobile) -->
<!DOCTYPE html><html lang="id"><head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lowongin — Riwayat Analisis Mobile</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
  <script id="tailwind-config">/** @type {import('tailwindcss').Config} */
globalThis.tailwind = globalThis.tailwind || {};
globalThis.tailwind.config = {
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        'match-tint': '#E6F7F5',
        'match-text': '#005049',
        'gap-tint': '#FFF4E8',
        'gap-text': '#6E3900',
        'light-primary': '#1F108E',
        'light-on-primary': '#FFFFFF',
        'light-primary-container': '#3730A3',
        'light-on-primary-container': '#E2DFFF',
        'light-secondary': '#006A61',
        'light-on-secondary': '#FFFFFF',
        'light-secondary-container': '#B3FFF3',
        'light-on-secondary-container': '#003732',
        'light-tertiary': '#904D00',
        'light-on-tertiary': '#FFFFFF',
        'light-tertiary-container': '#FFEDE3',
        'light-on-tertiary-container': '#4D2600',
        'light-error': '#BA1A1A',
        'light-on-error': '#FFFFFF',
        'light-error-container': '#FFEDEA',
        'light-on-error-container': '#93000A',
        'light-background': '#F8F9FF',
        'light-on-background': '#0B1C30',
        'light-surface': '#F8F9FF',
        'light-surface-dim': '#E5EEFF',
        'light-surface-bright': '#FFFFFF',
        'light-surface-container-lowest': '#FFFFFF',
        'light-surface-container-low': '#F3F6FC',
        'light-surface-container': '#EBF0FA',
        'light-surface-container-high': '#E2E8F5',
        'light-surface-container-highest': '#D3E4FE',
        'light-on-surface': '#0B1C30',
        'light-surface-variant': '#E4E0F1',
        'light-on-surface-variant': '#464553',
        'light-outline': '#777584',
        'light-outline-variant': '#C8C4D5',
        'light-inverse-surface': '#213145',
        'light-inverse-on-surface': '#EAF1FF',
        'light-inverse-primary': '#C3C0FF',
        'light-match': '#006A61',
        'light-on-match': '#FFFFFF',
        'light-match-container': '#B3FFF3',
        'light-on-match-container': '#003732',
        'light-gap': '#904D00',
        'light-on-gap': '#FFFFFF',
        'light-gap-container': '#FFEDE3',
        'light-on-gap-container': '#4D2600',
        'dark-primary': '#C3C0FF',
        'dark-on-primary': '#231691',
        'dark-primary-container': '#3730A3',
        'dark-on-primary-container': '#E2DFFF',
        'dark-secondary': '#6BD8CB',
        'dark-on-secondary': '#003732',
        'dark-secondary-container': '#005049',
        'dark-on-secondary-container': '#B3FFF3',
        'dark-tertiary': '#FFB77D',
        'dark-on-tertiary': '#4D2600',
        'dark-tertiary-container': '#6E3900',
        'dark-on-tertiary-container': '#FFDCC3',
        'dark-error': '#FFB4AB',
        'dark-on-error': '#690005',
        'dark-error-container': '#93000A',
        'dark-on-error-container': '#FFDAD6',
        'dark-background': '#0B1C30',
        'dark-on-background': '#EAF1FF',
        'dark-surface': '#0B1C30',
        'dark-surface-dim': '#0B1C30',
        'dark-surface-bright': '#213145',
        'dark-surface-container-lowest': '#081526',
        'dark-surface-container-low': '#102238',
        'dark-surface-container': '#162A42',
        'dark-surface-container-high': '#1E344F',
        'dark-surface-container-highest': '#28405E',
        'dark-on-surface': '#EAF1FF',
        'dark-surface-variant': '#464553',
        'dark-on-surface-variant': '#C8C4D5',
        'dark-outline': '#918F9E',
        'dark-outline-variant': '#464553',
        'dark-inverse-surface': '#EAF1FF',
        'dark-inverse-on-surface': '#213145',
        'dark-inverse-primary': '#544FC0',
        'dark-match': '#52DBCB',
        'dark-on-match': '#003732',
        'dark-match-container': '#005049',
        'dark-on-match-container': '#B3FFF3',
        'dark-gap': '#FFB77D',
        'dark-on-gap': '#4D2600',
        'dark-gap-container': '#6E3900',
        'dark-on-gap-container': '#FFDCC3',
      },
      borderRadius: {
        'sm': '6px',
        'DEFAULT': '8px',
        'md': '12px',
        'lg': '16px',
        'full': '9999px',
      },
      spacing: {
        'gutter-xs': '4px',
        'gutter-sm': '8px',
        'gutter-md': '16px',
        'gutter-lg': '24px',
        'gutter-xl': '32px',
        'section': '32px',
        'page-margin': '24px',
      },
      fontFamily: {
        'display': ['"Wix Madefor Display"', 'sans-serif'],
        'headline': ['"Wix Madefor Display"', 'sans-serif'],
        'title': ['"Instrument Sans"', 'sans-serif'],
        'body': ['"Instrument Sans"', 'sans-serif'],
        'label': ['"Instrument Sans"', 'sans-serif'],
        'mono': ['"Red Hat Mono"', 'monospace'],
      },
      fontSize: {
        'display-md': ['36px', { lineHeight: '44px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'display-md-mobile': ['28px', { lineHeight: '34px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg': ['28px', { lineHeight: '36px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg-mobile': ['22px', { lineHeight: '28px', letterSpacing: '-0.2px', fontWeight: '700' }],
        'headline-sm': ['20px', { lineHeight: '28px', letterSpacing: '-0.1px', fontWeight: '600' }],
        'title-md': ['16px', { lineHeight: '24px', letterSpacing: '0px', fontWeight: '600' }],
        'body-md': ['15px', { lineHeight: '22px', letterSpacing: '0px', fontWeight: '400' }],
        'body-sm': ['13px', { lineHeight: '20px', letterSpacing: '0px', fontWeight: '400' }],
        'label-lg': ['14px', { lineHeight: '20px', letterSpacing: '0.1px', fontWeight: '600' }],
        'label-sm': ['12px', { lineHeight: '16px', letterSpacing: '0.2px', fontWeight: '500' }],
        'mono-metric': ['32px', { lineHeight: '38px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'mono-sm': ['12px', { lineHeight: '16px', letterSpacing: '0px', fontWeight: '500' }],
      },
      transitionDuration: {
        'state-change': '120ms',
        'surface-enter': '220ms',
        'surface-exit': '150ms',
      },
      transitionDelay: {
        'state-change': '0ms',
        'surface-enter': '0ms',
        'surface-exit': '0ms',
      },
      transitionTimingFunction: {
        'state-change': 'ease-out',
        'surface-enter': 'cubic-bezier(0.2, 0, 0, 1)',
        'surface-exit': 'cubic-bezier(0.3, 0, 1, 1)',
      },
    },
  },
};
if (typeof module !== 'undefined') module.exports = globalThis.tailwind.config;
</script>
  <link href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@600;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Red+Hat+Mono:wght@500;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=block" rel="stylesheet">
  <style>
    .material-symbols-outlined { display: inline-block; width: 1em; height: 1em; line-height: 1 !important; box-sizing: content-box; overflow: hidden; white-space: nowrap; direction: ltr; vertical-align: middle; }
    [hidden] { display: none !important; }
  </style>
</head>
<body class="bg-light-surface text-light-on-surface font-body antialiased">
  <div class="min-h-[884px] flex flex-col" data-stitch-vh="min-h-[884px]===min-h-screen">
    <!-- Top Bar Ringkas Mobile (Hamburger Sidebar ala Streamlit) -->
    <header class="sticky top-0 z-20 bg-light-surface-container-lowest border-b border-light-outline-variant px-gutter-md py-gutter-sm flex items-center justify-between gap-gutter-sm">
      <div class="flex items-center gap-gutter-sm">
        <button id="btn-open-sidebar" type="button" aria-label="Buka menu navigasi" aria-controls="mobile-sidebar" aria-expanded="false" class="w-9 h-9 rounded flex items-center justify-center text-light-on-surface hover:bg-light-surface-container-low">
          <span class="material-symbols-outlined text-headline-sm" aria-hidden="true">menu</span>
        </button>
        <div class="w-8 h-8 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
          <span class="material-symbols-outlined text-title-md" aria-hidden="true">search</span>
        </div>
        <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
      </div>
      <button type="button" class="font-label text-label-sm text-light-error">Hapus semua</button>
    </header>

    <!-- Slide-over Sidebar Drawer (Streamlit Native Pattern) -->
    <div id="mobile-sidebar-backdrop" hidden class="fixed inset-0 z-40 bg-light-on-surface/40"></div>
    <aside id="mobile-sidebar" hidden aria-label="Navigasi utama" class="fixed inset-y-0 left-0 z-50 w-72 max-w-[85vw] bg-light-surface-container-low border-r border-light-outline-variant p-gutter-md flex flex-col justify-between gap-gutter-lg shadow-lg">
      <div class="flex flex-col gap-gutter-lg">
        <div class="flex items-center justify-between gap-gutter-sm">
          <div class="flex items-center gap-gutter-sm">
            <div class="w-9 h-9 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-title-md" aria-hidden="true">search</span>
            </div>
            <div class="flex flex-col">
              <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
              <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">NLP CV Agent</span>
            </div>
          </div>
          <button id="btn-close-sidebar" type="button" aria-label="Tutup menu navigasi" class="w-8 h-8 rounded flex items-center justify-center text-light-on-surface-variant hover:bg-light-surface-container">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">close</span>
          </button>
        </div>

        <nav class="flex flex-col gap-gutter-xs">
          <a href="../dashboard-mobile/DashboardMobile.html" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">dashboard</span>
            <span data-design-text-token="label-lg">Ringkasan</span>
          </a>
          <a href="../analisis-cv-mobile/AnalisisCVMobile.html" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">document_scanner</span>
            <span data-design-text-token="label-lg">Analisis CV</span>
          </a>
          <a href="../jelajahi-role-mobile/JelajahiRoleMobile.html" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded text-light-on-surface-variant hover:bg-light-surface-container font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">work_outline</span>
            <span data-design-text-token="label-lg">Jelajahi Role</span>
          </a>
          <a href="#" aria-current="page" class="flex items-center gap-gutter-sm px-gutter-md py-gutter-sm rounded bg-light-surface-container-highest text-light-primary font-label text-label-lg">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">history</span>
            <span data-design-text-token="label-lg">Riwayat</span>
          </a>
        </nav>
      </div>

      <div class="flex flex-col gap-gutter-md pt-gutter-md border-t border-light-outline-variant">
        <div class="flex items-start gap-gutter-sm p-gutter-sm rounded bg-light-surface-container-lowest border border-light-outline-variant">
          <span class="material-symbols-outlined text-light-secondary text-title-md shrink-0" aria-hidden="true">verified_user</span>
          <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
            CV diproses di sesi aktif dan tidak disimpan permanen.
          </p>
        </div>
        <div class="flex items-center gap-gutter-sm px-gutter-xs">
          <div class="w-9 h-9 rounded-full bg-light-primary text-light-on-primary flex items-center justify-center font-label text-label-sm shrink-0">RP</div>
          <div class="flex flex-col min-w-0">
            <span class="font-label text-label-lg text-light-on-surface truncate" data-design-text-token="label-lg">Raka Pratama</span>
            <span class="font-body text-body-sm text-light-on-surface-variant truncate" data-design-text-token="body-sm">Mahasiswa Informatika</span>
          </div>
        </div>
      </div>
    </aside>

    <main class="flex-1 p-gutter-md flex flex-col gap-gutter-md">
      <div class="flex flex-col gap-gutter-xs">
        <h1 class="font-headline text-headline-lg-mobile text-light-on-surface" data-design-text-token="headline-lg-mobile">Riwayat Analisis</h1>
        <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
          Tersimpan sementara hanya di sesi aktif ini.
        </p>
      </div>

      <!-- Ringkasan Sesi -->
      <div class="grid grid-cols-2 gap-gutter-sm">
        <div class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md flex flex-col gap-gutter-xs">
          <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">Total analisis</span>
          <span class="font-mono text-headline-sm text-light-on-surface tabular-nums" data-design-text-token="headline-sm">3</span>
        </div>
        <div class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md flex flex-col gap-gutter-xs">
          <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">Skor tertinggi</span>
          <span class="font-mono text-headline-sm text-match-text tabular-nums" data-design-text-token="headline-sm">78%</span>
        </div>
      </div>

      <!-- Kartu Riwayat Bertumpuk -->
      <article class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
        <div class="flex items-start justify-between gap-gutter-sm">
          <div>
            <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Frontend Developer</h2>
            <span class="font-mono text-mono-sm text-light-on-surface-variant" data-design-text-token="mono-sm">CV_Frontend.pdf</span>
          </div>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-mono text-mono-sm tabular-nums">78%</span>
        </div>
        <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
          Cocok: HTML, CSS, JavaScript, Figma · Gap: React, Testing
        </p>
        <div class="flex items-center justify-between pt-gutter-xs border-t border-light-outline-variant">
          <a href="../dashboard-mobile/DashboardMobile.html" class="font-label text-label-lg text-light-primary">Buka hasil</a>
          <button type="button" aria-label="Hapus riwayat" class="p-gutter-xs text-light-on-surface-variant hover:text-light-error">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">delete</span>
          </button>
        </div>
      </article>

      <article class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
        <div class="flex items-start justify-between gap-gutter-sm">
          <div>
            <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">UI/UX Designer</h2>
            <span class="font-mono text-mono-sm text-light-on-surface-variant" data-design-text-token="mono-sm">CV_Frontend.pdf</span>
          </div>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-mono text-mono-sm tabular-nums">71%</span>
        </div>
        <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
          Cocok: Figma, HTML, CSS · Gap: User Research
        </p>
        <div class="flex items-center justify-between pt-gutter-xs border-t border-light-outline-variant">
          <a href="../analisis-cv-mobile/AnalisisCVMobile.html" class="font-label text-label-lg text-light-primary">Buka hasil</a>
          <button type="button" aria-label="Hapus riwayat" class="p-gutter-xs text-light-on-surface-variant hover:text-light-error">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">delete</span>
          </button>
        </div>
      </article>

      <article class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
        <div class="flex items-start justify-between gap-gutter-sm">
          <div>
            <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Data Analyst</h2>
            <span class="font-mono text-mono-sm text-light-on-surface-variant" data-design-text-token="mono-sm">CV_Frontend.pdf</span>
          </div>
          <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-mono text-mono-sm tabular-nums">42%</span>
        </div>
        <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
          Gap utama: SQL, Python Pandas, Visualisasi
        </p>
        <div class="flex items-center justify-between pt-gutter-xs border-t border-light-outline-variant">
          <a href="../analisis-cv-mobile/AnalisisCVMobile.html" class="font-label text-label-lg text-light-primary">Buka hasil</a>
          <button type="button" aria-label="Hapus riwayat" class="p-gutter-xs text-light-on-surface-variant hover:text-light-error">
            <span class="material-symbols-outlined text-title-md" aria-hidden="true">delete</span>
          </button>
        </div>
      </article>
    </main>

  </div>

  <script>
    (function () {
      const openBtn = document.getElementById('btn-open-sidebar');
      const closeBtn = document.getElementById('btn-close-sidebar');
      const sidebar = document.getElementById('mobile-sidebar');
      const backdrop = document.getElementById('mobile-sidebar-backdrop');
      if (!openBtn || !closeBtn || !sidebar || !backdrop) return;
      function toggleSidebar(open) {
        sidebar.hidden = !open;
        backdrop.hidden = !open;
        openBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      }
      openBtn.addEventListener('click', function () { toggleSidebar(true); });
      closeBtn.addEventListener('click', function () { toggleSidebar(false); });
      backdrop.addEventListener('click', function () { toggleSidebar(false); });
    })();
  </script>


</body></html>

<!-- Lowongin — Pratinjau Ringkasan Analisis (Desktop) -->
<!DOCTYPE html><html lang="id"><head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lowongin — Pratinjau Ringkasan Analisis</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
  <script id="tailwind-config">/** @type {import('tailwindcss').Config} */
globalThis.tailwind = globalThis.tailwind || {};
globalThis.tailwind.config = {
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        'match-tint': '#E6F7F5',
        'match-text': '#005049',
        'gap-tint': '#FFF4E8',
        'gap-text': '#6E3900',
        'light-primary': '#1F108E',
        'light-on-primary': '#FFFFFF',
        'light-primary-container': '#3730A3',
        'light-on-primary-container': '#E2DFFF',
        'light-secondary': '#006A61',
        'light-on-secondary': '#FFFFFF',
        'light-secondary-container': '#B3FFF3',
        'light-on-secondary-container': '#003732',
        'light-tertiary': '#904D00',
        'light-on-tertiary': '#FFFFFF',
        'light-tertiary-container': '#FFEDE3',
        'light-on-tertiary-container': '#4D2600',
        'light-error': '#BA1A1A',
        'light-on-error': '#FFFFFF',
        'light-error-container': '#FFEDEA',
        'light-on-error-container': '#93000A',
        'light-background': '#F8F9FF',
        'light-on-background': '#0B1C30',
        'light-surface': '#F8F9FF',
        'light-surface-dim': '#E5EEFF',
        'light-surface-bright': '#FFFFFF',
        'light-surface-container-lowest': '#FFFFFF',
        'light-surface-container-low': '#F3F6FC',
        'light-surface-container': '#EBF0FA',
        'light-surface-container-high': '#E2E8F5',
        'light-surface-container-highest': '#D3E4FE',
        'light-on-surface': '#0B1C30',
        'light-surface-variant': '#E4E0F1',
        'light-on-surface-variant': '#464553',
        'light-outline': '#777584',
        'light-outline-variant': '#C8C4D5',
        'light-inverse-surface': '#213145',
        'light-inverse-on-surface': '#EAF1FF',
        'light-inverse-primary': '#C3C0FF',
        'light-match': '#006A61',
        'light-on-match': '#FFFFFF',
        'light-match-container': '#B3FFF3',
        'light-on-match-container': '#003732',
        'light-gap': '#904D00',
        'light-on-gap': '#FFFFFF',
        'light-gap-container': '#FFEDE3',
        'light-on-gap-container': '#4D2600',
        'dark-primary': '#C3C0FF',
        'dark-on-primary': '#231691',
        'dark-primary-container': '#3730A3',
        'dark-on-primary-container': '#E2DFFF',
        'dark-secondary': '#6BD8CB',
        'dark-on-secondary': '#003732',
        'dark-secondary-container': '#005049',
        'dark-on-secondary-container': '#B3FFF3',
        'dark-tertiary': '#FFB77D',
        'dark-on-tertiary': '#4D2600',
        'dark-tertiary-container': '#6E3900',
        'dark-on-tertiary-container': '#FFDCC3',
        'dark-error': '#FFB4AB',
        'dark-on-error': '#690005',
        'dark-error-container': '#93000A',
        'dark-on-error-container': '#FFDAD6',
        'dark-background': '#0B1C30',
        'dark-on-background': '#EAF1FF',
        'dark-surface': '#0B1C30',
        'dark-surface-dim': '#0B1C30',
        'dark-surface-bright': '#213145',
        'dark-surface-container-lowest': '#081526',
        'dark-surface-container-low': '#102238',
        'dark-surface-container': '#162A42',
        'dark-surface-container-high': '#1E344F',
        'dark-surface-container-highest': '#28405E',
        'dark-on-surface': '#EAF1FF',
        'dark-surface-variant': '#464553',
        'dark-on-surface-variant': '#C8C4D5',
        'dark-outline': '#918F9E',
        'dark-outline-variant': '#464553',
        'dark-inverse-surface': '#EAF1FF',
        'dark-inverse-on-surface': '#213145',
        'dark-inverse-primary': '#544FC0',
        'dark-match': '#52DBCB',
        'dark-on-match': '#003732',
        'dark-match-container': '#005049',
        'dark-on-match-container': '#B3FFF3',
        'dark-gap': '#FFB77D',
        'dark-on-gap': '#4D2600',
        'dark-gap-container': '#6E3900',
        'dark-on-gap-container': '#FFDCC3',
      },
      borderRadius: {
        'sm': '6px',
        'DEFAULT': '8px',
        'md': '12px',
        'lg': '16px',
        'full': '9999px',
      },
      spacing: {
        'gutter-xs': '4px',
        'gutter-sm': '8px',
        'gutter-md': '16px',
        'gutter-lg': '24px',
        'gutter-xl': '32px',
        'section': '32px',
        'page-margin': '24px',
      },
      fontFamily: {
        'display': ['"Wix Madefor Display"', 'sans-serif'],
        'headline': ['"Wix Madefor Display"', 'sans-serif'],
        'title': ['"Instrument Sans"', 'sans-serif'],
        'body': ['"Instrument Sans"', 'sans-serif'],
        'label': ['"Instrument Sans"', 'sans-serif'],
        'mono': ['"Red Hat Mono"', 'monospace'],
      },
      fontSize: {
        'display-md': ['36px', { lineHeight: '44px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'display-md-mobile': ['28px', { lineHeight: '34px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg': ['28px', { lineHeight: '36px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg-mobile': ['22px', { lineHeight: '28px', letterSpacing: '-0.2px', fontWeight: '700' }],
        'headline-sm': ['20px', { lineHeight: '28px', letterSpacing: '-0.1px', fontWeight: '600' }],
        'title-md': ['16px', { lineHeight: '24px', letterSpacing: '0px', fontWeight: '600' }],
        'body-md': ['15px', { lineHeight: '22px', letterSpacing: '0px', fontWeight: '400' }],
        'body-sm': ['13px', { lineHeight: '20px', letterSpacing: '0px', fontWeight: '400' }],
        'label-lg': ['14px', { lineHeight: '20px', letterSpacing: '0.1px', fontWeight: '600' }],
        'label-sm': ['12px', { lineHeight: '16px', letterSpacing: '0.2px', fontWeight: '500' }],
        'mono-metric': ['32px', { lineHeight: '38px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'mono-sm': ['12px', { lineHeight: '16px', letterSpacing: '0px', fontWeight: '500' }],
      },
      transitionDuration: {
        'state-change': '120ms',
        'surface-enter': '220ms',
        'surface-exit': '150ms',
      },
      transitionDelay: {
        'state-change': '0ms',
        'surface-enter': '0ms',
        'surface-exit': '0ms',
      },
      transitionTimingFunction: {
        'state-change': 'ease-out',
        'surface-enter': 'cubic-bezier(0.2, 0, 0, 1)',
        'surface-exit': 'cubic-bezier(0.3, 0, 1, 1)',
      },
    },
  },
};
if (typeof module !== 'undefined') module.exports = globalThis.tailwind.config;
</script>
  <link href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@600;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Red+Hat+Mono:wght@500;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=block" rel="stylesheet">
  <style>
    .material-symbols-outlined { display: inline-block; width: 1em; height: 1em; line-height: 1 !important; box-sizing: content-box; overflow: hidden; white-space: nowrap; direction: ltr; vertical-align: middle; }
    [hidden] { display: none !important; }
  </style>
</head>
<body class="bg-light-surface text-light-on-surface font-body antialiased">
  <div class="min-h-[1024px] flex flex-col" data-stitch-vh="min-h-[1024px]===min-h-screen">
    <!-- Header Kontekstual -->
    <header class="bg-light-surface-container-lowest border-b border-light-outline-variant px-gutter-xl py-gutter-md flex flex-wrap items-center justify-between gap-gutter-md">
      <div class="flex items-center gap-gutter-md">
        <a href="../analisis-cv-desktop/AnalisisCVDesktop.html" class="inline-flex items-center gap-gutter-xs px-gutter-md py-gutter-xs rounded bg-light-surface-container-low border border-light-outline-variant text-light-on-surface hover:bg-light-surface-container font-label text-label-lg">
          <span class="material-symbols-outlined text-title-md" aria-hidden="true">arrow_back</span>
          <span data-design-text-token="label-lg">Kembali ke Analisis CV</span>
        </a>
        <div class="flex flex-col">
          <span class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Pratinjau Ringkasan Analisis</span>
          <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Siap disimpan sebagai catatan belajar pribadi</span>
        </div>
      </div>

      <div class="flex items-center gap-gutter-xs bg-light-surface-container-low p-gutter-xs rounded border border-light-outline-variant">
        <button type="button" data-fmt="visual" class="fmt-btn px-gutter-md py-gutter-xs rounded-sm bg-light-primary text-light-on-primary font-label text-label-sm">Tampilan Dokumen</button>
        <button type="button" data-fmt="markdown" class="fmt-btn px-gutter-md py-gutter-xs rounded-sm text-light-on-surface-variant font-label text-label-sm">Format Teks (.md)</button>
      </div>
    </header>

    <!-- Konten Pratinjau Laporan -->
    <main class="flex-1 p-gutter-xl">
      <div class="max-w-3xl mx-auto">
        <!-- Tampilan Dokumen Rapi -->
        <article id="fmt-visual" class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-xl shadow-sm flex flex-col gap-gutter-lg">
          <!-- Kop Ringkasan -->
          <header class="flex flex-col sm:flex-row sm:items-center justify-between gap-gutter-md pb-gutter-lg border-b border-light-outline-variant">
            <div class="flex items-center gap-gutter-sm">
              <div class="w-9 h-9 rounded bg-light-primary text-light-on-primary flex items-center justify-center shrink-0">
                <span class="material-symbols-outlined text-headline-sm" aria-hidden="true">search</span>
              </div>
              <div class="flex flex-col">
                <span class="font-headline text-headline-sm text-light-on-surface" data-design-text-token="headline-sm">Lowongin</span>
                <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Ringkasan Kecocokan CV &amp; Role</span>
              </div>
            </div>
            <div class="flex flex-col sm:items-end gap-gutter-xs">
              <span class="font-mono text-mono-sm text-light-on-surface" data-design-text-token="mono-sm">CV_Frontend.pdf</span>
              <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Kandidat: Raka Pratama · Mahasiswa / Fresh Graduate</span>
            </div>
          </header>

          <!-- Skor & Role -->
          <section class="p-gutter-lg rounded bg-light-surface-container-low border border-light-outline-variant flex flex-col sm:flex-row sm:items-center justify-between gap-gutter-md">
            <div class="flex flex-col gap-gutter-xs">
              <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">Role target</span>
              <h1 class="font-headline text-headline-lg text-light-on-surface" data-design-text-token="headline-lg">Frontend Developer</h1>
              <span class="self-start px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm" data-design-text-token="label-sm">Cukup cocok</span>
            </div>
            <div class="flex flex-col sm:items-end">
              <span class="font-mono text-display-md text-match-text tabular-nums" data-design-text-token="display-md">78%</span>
              <span class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">4 skill cocok · 3 skill gap</span>
            </div>
          </section>

          <!-- Dua Kolom Skill -->
          <section class="grid grid-cols-1 md:grid-cols-2 gap-gutter-lg">
            <div class="p-gutter-md rounded border border-light-outline-variant flex flex-col gap-gutter-sm">
              <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Skill yang cocok</h2>
              <div class="flex flex-wrap gap-gutter-xs">
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">HTML</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">CSS</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">JavaScript</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">Figma</span>
              </div>
            </div>

            <div class="p-gutter-md rounded border border-light-outline-variant flex flex-col gap-gutter-sm">
              <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Skill yang perlu dikembangkan</h2>
              <div class="flex flex-wrap gap-gutter-xs">
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">React</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Testing</span>
                <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Accessibility</span>
              </div>
            </div>
          </section>

          <!-- Bukti CV -->
          <section class="flex flex-col gap-gutter-sm">
            <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Bukti yang ditemukan di CV</h2>
            <ul class="flex flex-col gap-gutter-xs font-body text-body-sm text-light-on-surface-variant list-disc list-inside">
              <li>CSS &amp; HTML: disebut dalam proyek landing page responsif acara kampus.</li>
              <li>JavaScript &amp; Figma: tercatat pada pengalaman kepanitiaan dan validasi form.</li>
              <li>React, Testing, Accessibility: belum ditemukan pada teks CV saat ini.</li>
            </ul>
          </section>

          <!-- Rencana Belajar 3 Minggu -->
          <section class="flex flex-col gap-gutter-sm">
            <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Rencana belajar prioritas</h2>
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-gutter-md">
              <div class="p-gutter-md rounded bg-light-surface-container-low border border-light-outline-variant">
                <span class="font-label text-label-lg text-light-primary" data-design-text-token="label-lg">Minggu 1</span>
                <p class="mt-gutter-xs font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Komponen &amp; state dasar di React.</p>
              </div>
              <div class="p-gutter-md rounded bg-light-surface-container-low border border-light-outline-variant">
                <span class="font-label text-label-lg text-light-primary" data-design-text-token="label-lg">Minggu 2</span>
                <p class="mt-gutter-xs font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Tambahkan 2–3 unit test sederhana.</p>
              </div>
              <div class="p-gutter-md rounded bg-light-surface-container-low border border-light-outline-variant">
                <span class="font-label text-label-lg text-light-primary" data-design-text-token="label-lg">Minggu 3</span>
                <p class="mt-gutter-xs font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">Audit kontras &amp; label aksesibilitas.</p>
              </div>
            </div>
          </section>

          <!-- Catatan Transparansi -->
          <footer class="pt-gutter-md border-t border-light-outline-variant flex items-start gap-gutter-sm text-light-on-surface-variant">
            <span class="material-symbols-outlined text-light-primary text-title-md shrink-0" aria-hidden="true">info</span>
            <p class="font-body text-body-sm text-pretty" data-design-text-token="body-sm">
              Catatan: Ringkasan ini dibuat sebagai panduan belajar pribadi oleh Lowongin. Skor 78% bukan keputusan perekrutan. OCR hanya dipakai apabila CV diunggah dalam bentuk gambar atau hasil scan.
            </p>
          </footer>
        </article>

        <!-- Format Teks (.md) -->
        <article id="fmt-markdown" hidden class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-xl shadow-sm flex flex-col gap-gutter-md">
          <div class="flex items-center justify-between">
            <span class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Salinan Ringkasan Markdown</span>
            <span class="font-mono text-mono-sm text-light-on-surface-variant" data-design-text-token="mono-sm">ringkasan-frontend.md</span>
          </div>
          <pre class="p-gutter-md rounded bg-light-surface-container-low border border-light-outline-variant font-mono text-mono-sm text-light-on-surface overflow-x-auto whitespace-pre-wrap"># Ringkasan Analisis Lowongin
Berkas CV: CV_Frontend.pdf
Role Target: Frontend Developer (Mahasiswa / Fresh Graduate)
Skor Kecocokan: 78% (Cukup cocok)

## Skill yang Cocok
- HTML, CSS, JavaScript, Figma

## Skill yang Perlu Dikembangkan
- React, Testing, Accessibility

## Catatan
Skor adalah panduan persiapan diri, bukan jaminan diterima kerja.</pre>
        </article>
      </div>
    </main>
  </div>

  <script>
    (function () {
      const btns = document.querySelectorAll('.fmt-btn');
      const v = document.getElementById('fmt-visual');
      const m = document.getElementById('fmt-markdown');
      btns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          const fmt = btn.getAttribute('data-fmt');
          v.hidden = fmt !== 'visual';
          m.hidden = fmt !== 'markdown';
          btns.forEach(function (b) {
            const active = b.getAttribute('data-fmt') === fmt;
            b.classList.toggle('bg-light-primary', active);
            b.classList.toggle('text-light-on-primary', active);
            b.classList.toggle('text-light-on-surface-variant', !active);
          });
        });
      });
    })();
  </script>


</body></html>

<!-- Lowongin — Pratinjau Ringkasan Analisis (Mobile) -->
<!DOCTYPE html><html lang="id"><head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lowongin — Pratinjau Ringkasan Mobile</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
  <script id="tailwind-config">/** @type {import('tailwindcss').Config} */
globalThis.tailwind = globalThis.tailwind || {};
globalThis.tailwind.config = {
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        'match-tint': '#E6F7F5',
        'match-text': '#005049',
        'gap-tint': '#FFF4E8',
        'gap-text': '#6E3900',
        'light-primary': '#1F108E',
        'light-on-primary': '#FFFFFF',
        'light-primary-container': '#3730A3',
        'light-on-primary-container': '#E2DFFF',
        'light-secondary': '#006A61',
        'light-on-secondary': '#FFFFFF',
        'light-secondary-container': '#B3FFF3',
        'light-on-secondary-container': '#003732',
        'light-tertiary': '#904D00',
        'light-on-tertiary': '#FFFFFF',
        'light-tertiary-container': '#FFEDE3',
        'light-on-tertiary-container': '#4D2600',
        'light-error': '#BA1A1A',
        'light-on-error': '#FFFFFF',
        'light-error-container': '#FFEDEA',
        'light-on-error-container': '#93000A',
        'light-background': '#F8F9FF',
        'light-on-background': '#0B1C30',
        'light-surface': '#F8F9FF',
        'light-surface-dim': '#E5EEFF',
        'light-surface-bright': '#FFFFFF',
        'light-surface-container-lowest': '#FFFFFF',
        'light-surface-container-low': '#F3F6FC',
        'light-surface-container': '#EBF0FA',
        'light-surface-container-high': '#E2E8F5',
        'light-surface-container-highest': '#D3E4FE',
        'light-on-surface': '#0B1C30',
        'light-surface-variant': '#E4E0F1',
        'light-on-surface-variant': '#464553',
        'light-outline': '#777584',
        'light-outline-variant': '#C8C4D5',
        'light-inverse-surface': '#213145',
        'light-inverse-on-surface': '#EAF1FF',
        'light-inverse-primary': '#C3C0FF',
        'light-match': '#006A61',
        'light-on-match': '#FFFFFF',
        'light-match-container': '#B3FFF3',
        'light-on-match-container': '#003732',
        'light-gap': '#904D00',
        'light-on-gap': '#FFFFFF',
        'light-gap-container': '#FFEDE3',
        'light-on-gap-container': '#4D2600',
        'dark-primary': '#C3C0FF',
        'dark-on-primary': '#231691',
        'dark-primary-container': '#3730A3',
        'dark-on-primary-container': '#E2DFFF',
        'dark-secondary': '#6BD8CB',
        'dark-on-secondary': '#003732',
        'dark-secondary-container': '#005049',
        'dark-on-secondary-container': '#B3FFF3',
        'dark-tertiary': '#FFB77D',
        'dark-on-tertiary': '#4D2600',
        'dark-tertiary-container': '#6E3900',
        'dark-on-tertiary-container': '#FFDCC3',
        'dark-error': '#FFB4AB',
        'dark-on-error': '#690005',
        'dark-error-container': '#93000A',
        'dark-on-error-container': '#FFDAD6',
        'dark-background': '#0B1C30',
        'dark-on-background': '#EAF1FF',
        'dark-surface': '#0B1C30',
        'dark-surface-dim': '#0B1C30',
        'dark-surface-bright': '#213145',
        'dark-surface-container-lowest': '#081526',
        'dark-surface-container-low': '#102238',
        'dark-surface-container': '#162A42',
        'dark-surface-container-high': '#1E344F',
        'dark-surface-container-highest': '#28405E',
        'dark-on-surface': '#EAF1FF',
        'dark-surface-variant': '#464553',
        'dark-on-surface-variant': '#C8C4D5',
        'dark-outline': '#918F9E',
        'dark-outline-variant': '#464553',
        'dark-inverse-surface': '#EAF1FF',
        'dark-inverse-on-surface': '#213145',
        'dark-inverse-primary': '#544FC0',
        'dark-match': '#52DBCB',
        'dark-on-match': '#003732',
        'dark-match-container': '#005049',
        'dark-on-match-container': '#B3FFF3',
        'dark-gap': '#FFB77D',
        'dark-on-gap': '#4D2600',
        'dark-gap-container': '#6E3900',
        'dark-on-gap-container': '#FFDCC3',
      },
      borderRadius: {
        'sm': '6px',
        'DEFAULT': '8px',
        'md': '12px',
        'lg': '16px',
        'full': '9999px',
      },
      spacing: {
        'gutter-xs': '4px',
        'gutter-sm': '8px',
        'gutter-md': '16px',
        'gutter-lg': '24px',
        'gutter-xl': '32px',
        'section': '32px',
        'page-margin': '24px',
      },
      fontFamily: {
        'display': ['"Wix Madefor Display"', 'sans-serif'],
        'headline': ['"Wix Madefor Display"', 'sans-serif'],
        'title': ['"Instrument Sans"', 'sans-serif'],
        'body': ['"Instrument Sans"', 'sans-serif'],
        'label': ['"Instrument Sans"', 'sans-serif'],
        'mono': ['"Red Hat Mono"', 'monospace'],
      },
      fontSize: {
        'display-md': ['36px', { lineHeight: '44px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'display-md-mobile': ['28px', { lineHeight: '34px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg': ['28px', { lineHeight: '36px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'headline-lg-mobile': ['22px', { lineHeight: '28px', letterSpacing: '-0.2px', fontWeight: '700' }],
        'headline-sm': ['20px', { lineHeight: '28px', letterSpacing: '-0.1px', fontWeight: '600' }],
        'title-md': ['16px', { lineHeight: '24px', letterSpacing: '0px', fontWeight: '600' }],
        'body-md': ['15px', { lineHeight: '22px', letterSpacing: '0px', fontWeight: '400' }],
        'body-sm': ['13px', { lineHeight: '20px', letterSpacing: '0px', fontWeight: '400' }],
        'label-lg': ['14px', { lineHeight: '20px', letterSpacing: '0.1px', fontWeight: '600' }],
        'label-sm': ['12px', { lineHeight: '16px', letterSpacing: '0.2px', fontWeight: '500' }],
        'mono-metric': ['32px', { lineHeight: '38px', letterSpacing: '-0.5px', fontWeight: '700' }],
        'mono-sm': ['12px', { lineHeight: '16px', letterSpacing: '0px', fontWeight: '500' }],
      },
      transitionDuration: {
        'state-change': '120ms',
        'surface-enter': '220ms',
        'surface-exit': '150ms',
      },
      transitionDelay: {
        'state-change': '0ms',
        'surface-enter': '0ms',
        'surface-exit': '0ms',
      },
      transitionTimingFunction: {
        'state-change': 'ease-out',
        'surface-enter': 'cubic-bezier(0.2, 0, 0, 1)',
        'surface-exit': 'cubic-bezier(0.3, 0, 1, 1)',
      },
    },
  },
};
if (typeof module !== 'undefined') module.exports = globalThis.tailwind.config;
</script>
  <link href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@600;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Red+Hat+Mono:wght@500;700&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=block" rel="stylesheet">
  <style>
    .material-symbols-outlined { display: inline-block; width: 1em; height: 1em; line-height: 1 !important; box-sizing: content-box; overflow: hidden; white-space: nowrap; direction: ltr; vertical-align: middle; }
    [hidden] { display: none !important; }
  </style>
</head>
<body class="bg-light-surface text-light-on-surface font-body antialiased">
  <div class="min-h-[884px] flex flex-col" data-stitch-vh="min-h-[884px]===min-h-screen">
    <!-- Top Bar Kontekstual Mobile -->
    <header class="sticky top-0 z-20 bg-light-surface-container-lowest border-b border-light-outline-variant px-gutter-md py-gutter-sm flex items-center gap-gutter-sm">
      <a href="../analisis-cv-mobile/AnalisisCVMobile.html" aria-label="Kembali ke Analisis CV" class="p-gutter-xs rounded text-light-on-surface hover:bg-light-surface-container-low">
        <span class="material-symbols-outlined text-title-md" aria-hidden="true">arrow_back</span>
      </a>
      <div class="flex flex-col min-w-0">
        <span class="font-title text-title-md text-light-on-surface truncate" data-design-text-token="title-md">Ringkasan Analisis</span>
        <span class="font-mono text-mono-sm text-light-on-surface-variant truncate" data-design-text-token="mono-sm">CV_Frontend.pdf</span>
      </div>
    </header>

    <main class="flex-1 p-gutter-md flex flex-col gap-gutter-md">
      <!-- Ringkasan Skor -->
      <section class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex items-center justify-between gap-gutter-md">
        <div class="flex flex-col gap-gutter-xs">
          <span class="font-label text-label-sm text-light-on-surface-variant" data-design-text-token="label-sm">Role target</span>
          <h1 class="font-headline text-headline-lg-mobile text-light-on-surface" data-design-text-token="headline-lg-mobile">Frontend Developer</h1>
          <span class="self-start px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">Cukup cocok</span>
        </div>
        <span class="font-mono text-display-md-mobile text-match-text tabular-nums" data-design-text-token="display-md-mobile">78%</span>
      </section>

      <!-- Skill Cocok & Gap -->
      <section class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-md">
        <div class="flex flex-col gap-gutter-xs">
          <h2 class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Skill yang cocok</h2>
          <div class="flex flex-wrap gap-gutter-xs">
            <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">HTML</span>
            <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">CSS</span>
            <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">JavaScript</span>
            <span class="px-gutter-sm py-gutter-xs rounded-full bg-match-tint text-match-text font-label text-label-sm">Figma</span>
          </div>
        </div>

        <div class="flex flex-col gap-gutter-xs">
          <h2 class="font-label text-label-lg text-light-on-surface" data-design-text-token="label-lg">Perlu dikembangkan</h2>
          <div class="flex flex-wrap gap-gutter-xs">
            <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">React</span>
            <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Testing</span>
            <span class="px-gutter-sm py-gutter-xs rounded-full bg-gap-tint text-gap-text font-label text-label-sm">Accessibility</span>
          </div>
        </div>
      </section>

      <!-- Bukti & Rencana Belajar -->
      <section class="bg-light-surface-container-lowest border border-light-outline-variant rounded-md p-gutter-md shadow-sm flex flex-col gap-gutter-sm">
        <h2 class="font-title text-title-md text-light-on-surface" data-design-text-token="title-md">Rencana belajar 3 minggu</h2>
        <div class="flex flex-col gap-gutter-xs font-body text-body-sm text-light-on-surface-variant">
          <p data-design-text-token="body-sm">Minggu 1: Komponen &amp; state dasar di React.</p>
          <p data-design-text-token="body-sm">Minggu 2: Tambahkan 2–3 unit test sederhana.</p>
          <p data-design-text-token="body-sm">Minggu 3: Audit kontras &amp; label aksesibilitas.</p>
        </div>
      </section>

      <p class="font-body text-body-sm text-light-on-surface-variant" data-design-text-token="body-sm">
        Catatan: Skor adalah panduan belajar pribadi, bukan keputusan perekrutan. OCR hanya dipakai untuk CV gambar/scan.
      </p>
    </main>
  </div>


</body></html>