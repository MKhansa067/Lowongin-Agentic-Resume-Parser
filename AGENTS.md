# AGENTS.md — Lowongin

## Tujuan

Lowongin adalah aplikasi NLP CV Agent untuk mengunggah CV/menempel teks, mengekstrak teks, mengenali skill, membandingkan CV dengan role target, lalu menampilkan skor, bukti CV, skill gap, dan roadmap belajar.

Semua pengembangan dikerjakan di:

```text
D:\Tugas Kuliah\Semester 7\NLP\UAS\Lowongin
```

## Sumber kebenaran

Urutan prioritas:

1. `.agents` - daftar skill yang diperlukan untuk pengembangan streamlit dan UI/UX. Gunakan skill secara bijak sesuai kebutuhan, harus hemat token.
2. `SYSTEM.md` — mapping komponen ke Python + Streamlit.
3. `DESIGN.md` — visual, layout, token, responsive behavior, konten, dan state UI.
4. `Lowongin_Design.figcraft` — referensi visual Figcraft. File ini arsip Figcraft berisi `document.json`; gunakan MCP Figcraft bila tersedia untuk inspeksi node, ukuran, layout, dan screenshot.
5. File ini — aturan kerja proyek.

File referensi yang tersedia bernama `Lowongin_Design.figcraft`, bukan `Lowongin_Design.fig`. Jangan mengganti ekstensi atau membuat salinan tanpa kebutuhan.

Jika implementasi dan desain berbeda, pertahankan fungsi native Streamlit, lalu sesuaikan layout/styling dengan `DESIGN.md`. Jangan menambah komponen custom berat untuk menggantikan widget native.

## Stack dan batasan

- Target utama: Python + Streamlit.
- Gunakan API native: `st.navigation`, `st.Page`, `st.sidebar`, `st.file_uploader`, `st.tabs`, `st.text_area`, `st.text_input`, `st.pills`, `st.selectbox`, `st.metric`, `st.progress`, `st.container(border=True)`, `st.columns`, `st.expander`, `st.download_button`, `st.dataframe`, `st.info`, `st.caption`, dan `st.status` bila tersedia.
- Gunakan `st.session_state` untuk state sesi, step analisis, hasil sementara, dan riwayat sementara.
- Default storage sementara. Jangan simpan teks CV permanen tanpa kebutuhan dan persetujuan eksplisit.
- Gunakan `pypdf` untuk PDF teks dan `pytesseract` hanya untuk scan/gambar bila dependency tersedia.
- Jangan menambah dependency, backend kompleks, chart/SVG custom, atau frontend custom sebelum kebutuhan terkonfirmasi.
- Data contoh hanya untuk demo/empty state; UI memakai Bahasa Indonesia.

## Struktur halaman

Gunakan `st.navigation` dengan empat halaman: `Ringkasan`, `Analisis CV`, `Jelajahi Role`, dan `Riwayat`.

Shell:

- Desktop: sidebar kiri dan konten utama responsif.
- Mobile: `st.sidebar` menjadi drawer native Streamlit.
- Sidebar memuat logo `Lowongin`, subtitle `NLP CV Agent`, navigasi, privasi, dan profil.
- Item aktif memiliki primary surface dan kontras jelas.
- Konten memakai margin 24 px, gutter responsif, section gap 32 px.

## Design system

### Warna

Gunakan token `DESIGN.md`; jangan membuat warna ad hoc.

- Primary light: `#1F108E`; primary container: `#3730A3`; on-primary: `#FFFFFF`.
- Match: `#006A61`; match tint: `#E6F7F5`; match text: `#005049`.
- Gap: `#904D00`; gap tint: `#FFF4E8`; gap text: `#6E3900`.
- Background/surface: `#F8F9FF`; on-surface: `#0B1C30`.
- Surface low/container/high/highest: `#F3F6FC` / `#EBF0FA` / `#E2E8F5` / `#D3E4FE`.
- Outline/variant: `#777584` / `#C8C4D5`.
- Error/container/on-container: `#BA1A1A` / `#FFEDEA` / `#93000A`.
- Dark mode memakai token `dark-*` dari `DESIGN.md`; jangan membalik warna manual.

Konfigurasi tema dasar:

```toml
[theme]
base = "light"
primaryColor = "#1F108E"
backgroundColor = "#F8F9FF"
secondaryBackgroundColor = "#F3F6FC"
textColor = "#0B1C30"
font = "sans serif"
```

### Tipografi

- Display/headline: `Wix Madefor Display`; title/body/label: `Instrument Sans`; metric/filename: `Red Hat Mono`.
- `display-md`: 36/44 px, 700; `headline-lg`: 28/36 px, 700; `headline-sm`: 20/28 px, 600.
- `title-md`: 16/24 px, 600; `body-md`: 15/22 px, 400; `body-sm`: 13/20 px, 400.
- `label-lg`: 14/20 px, 600; `label-sm`: 12/16 px, 500; `mono-metric`: 32/38 px, 700; `mono-sm`: 12/16 px, 500.

### Spacing, radius, motion

- Spacing: 4, 8, 16, 24, 32 px (`gutter-xs` sampai `gutter-xl`); section 32 px; page margin 24 px.
- Radius: 6, 8, 12, 16 px; pill 9999 px.
- State change: 120 ms ease-out. Surface enter: 220 ms, `cubic-bezier(0.2, 0, 0, 1)`. Surface exit: 150 ms, `cubic-bezier(0.3, 0, 1, 1)`.
- Streamlit native state behavior cukup; jangan memaksa animasi custom.

## Mapping komponen

### App shell dan navigasi

| Elemen | Implementasi |
|---|---|
| Sidebar/drawer | `st.sidebar` + `st.navigation` + `st.Page` |
| Logo | `st.logo` atau `st.sidebar.markdown` |
| Menu empat halaman | `st.navigation([...])` |
| Privasi | `st.sidebar.info(...)` |
| Profil | `st.sidebar.caption(...)` atau markdown ringan |

### Dashboard Ringkasan

| Elemen | Implementasi |
|---|---|
| Header sapaan | `st.title` + `st.caption` |
| Analisis CV baru | `st.button(..., type="primary")` + `st.switch_page(...)` bila tersedia |
| Upload CV | `st.file_uploader(..., type=["pdf", "png", "jpg"])` |
| Tempel teks | `st.tabs` + `st.text_area` |
| Role/level | `st.text_input` + `st.pills` + `st.selectbox` |
| Skor | `st.metric` + `st.progress(score / 100)` |
| Skill/gap | `st.columns(2)` + `st.container(border=True)` + pills/markdown |
| Bukti/rekomendasi | `st.expander` + `st.container(border=True)` |
| Bandingkan role | `st.dataframe`; container bertumpuk pada layar sempit |
| Disclaimer/OCR | `st.info` atau `st.caption` |

### Alur Analisis CV

State step disimpan sebagai `st.session_state["step"]`:

1. **Unggah CV** — `st.tabs` + `st.file_uploader`/`st.text_area`.
2. **Pilih role dan level** — `st.text_input`, `st.pills`, `st.selectbox`.
3. **Proses dan hasil** — `st.status`/`st.progress`, skor, skill, gap, bukti, rekomendasi.

Gunakan indikator teks atau `st.progress`; hindari stepper horizontal custom kompleks. Sediakan lanjut/kembali.

Ringkasan laporan memakai `st.expander("Pratinjau Ringkasan")` dan `st.download_button("Unduh Ringkasan (.txt / .md)", ...)`. Isi laporan: role, level, skor, skill cocok, gap, bukti CV, rekomendasi, disclaimer.

### Jelajahi Role

- Pencarian: `st.text_input("Cari role...")`.
- Filter: `st.pills`.
- Daftar role: `st.columns(2)` + `st.container(border=True)`.
- Kartu memuat nama role, level, skill wajib, dan tombol `Analisis dengan role ini`.
- Filter bekerja pada data role di Python, bukan manipulasi DOM/JavaScript.

### Riwayat Analisis

- Data sementara di `st.session_state` atau JSON/SQLite lokal ringan bila diperlukan.
- Desktop: `st.dataframe`; responsive: loop `st.container(border=True)`.
- Setiap item punya tombol `Lihat hasil` dengan `key` unik.
- Sediakan hapus eksplisit; jangan menghapus data tanpa aksi pengguna.

## State UI wajib

Sediakan representasi konsisten untuk:

- initial/empty: belum ada CV;
- uploaded/ready: file siap dianalisis;
- processing: membaca CV, mengekstrak skill, mencocokkan role;
- success: skor dan alasan tersedia;
- error: teks gagal dibaca, PDF terkunci, scan buram, atau halaman kosong;
- privacy notice: CV hanya diproses pada sesi aktif.

Error menjelaskan masalah dan memberi aksi pemulihan: unggah ulang atau tempel teks manual. Jangan tampilkan stack trace kepada pengguna.

## Aturan NLP dan hasil

- Bedakan ekstraksi teks langsung dan OCR.
- Jalankan OCR hanya untuk gambar/scan atau hasil ekstraksi kosong/tidak memadai.
- Tampilkan bukti teks CV yang mendasari skill cocok/gap.
- Skor adalah panduan persiapan diri, bukan keputusan atau jaminan perekrutan.
- Jangan mengarang skill tanpa bukti CV.
- Validasi file kosong, format/ukuran tidak didukung, PDF terkunci, teks kosong, dan role kosong. Batas desain upload: 5 MB.
- Normalisasi hasil secara deterministik bila memungkinkan.

## Aksesibilitas dan kualitas UI

- Semua kontrol memiliki label terlihat atau label aksesibel.
- Ikon dekoratif memakai `aria-hidden`; ikon bukan satu-satunya label aksi.
- Tombol hapus, navigasi, unduh, unggah, dan error memiliki nama aksi jelas.
- Pertahankan focus state, keyboard flow, kontras warna, dan target klik layak.
- Gunakan heading berurutan, tabel dengan header, progress bernilai, dan alert untuk error.
- Layout usable desktop/mobile; jangan mengandalkan hover sebagai satu-satunya feedback.

## Aturan coding

- Ikuti struktur dan dependency yang sudah ada. Jika folder kosong, mulai dari struktur Streamlit paling kecil yang dapat dijalankan.
- Pisahkan data role, ekstraksi CV, scoring, dan rendering hanya bila pemisahan mengurangi kompleksitas nyata.
- Hindari abstraksi/factory/interface dengan satu implementasi.
- Validasi semua input upload/form pada boundary.
- Tangani error yang mencegah kehilangan data atau sesi rusak.
- Jangan commit rahasia, file CV, cache, atau output sementara.
- Jangan mengubah `DESIGN.md`, `SYSTEM.md`, atau file Figcraft kecuali diminta.
- Komentar hanya untuk alasan non-obvious.

## Verifikasi sebelum selesai

1. Jalankan aplikasi dari folder proyek dengan command Streamlit yang tersedia.
2. Pastikan empat halaman navigasi dapat dibuka.
3. Uji PDF, gambar, file >5 MB, file kosong, dan tempel teks.
4. Uji state kosong, processing, success, error, hapus, dan re-run.
5. Uji pencarian role, kategori, level, unduh ringkasan, dan riwayat.
6. Periksa layout desktop dan mobile.
7. Pastikan tidak ada traceback pada UI, teks CV tidak tersimpan permanen tanpa alasan, dan kontrol utama dapat diakses keyboard.
8. Jalankan formatter/linter/test yang tersedia di repository.
9. Untuk logika non-trivial, tinggalkan minimal satu self-check atau test kecil yang dapat dijalankan.

## Checklist desain

- [ ] Warna, tipografi, spacing, radius, dan motion memakai token `DESIGN.md`.
- [ ] Sidebar desktop dan drawer mobile mengikuti shell desain.
- [ ] Komponen memakai mapping native `SYSTEM.md`.
- [ ] Semua state UI utama tersedia.
- [ ] Skor menyertakan progress, label interpretasi, dan disclaimer.
- [ ] Skill cocok memakai visual match; skill gap memakai visual gap.
- [ ] Bukti CV dan alasan rekomendasi terlihat.
- [ ] Error memiliki pesan manusiawi dan aksi pemulihan.
- [ ] Privasi CV dijelaskan.
- [ ] Referensi `Lowongin_Design.figcraft` dicek lewat MCP Figcraft atau arsip `document.json` sebelum perubahan visual besar.

## Referensi

- `D:\Tugas Kuliah\Semester 7\NLP\UAS\DESIGN.md`
- `D:\Tugas Kuliah\Semester 7\NLP\UAS\SYSTEM.md`
- `D:\Tugas Kuliah\Semester 7\NLP\UAS\Lowongin_Design.figcraft`
- Folder kerja: `D:\Tugas Kuliah\Semester 7\NLP\UAS\Lowongin`
