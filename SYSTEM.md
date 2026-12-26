# Lowongin — Streamlit Component Mapping

Panduan pemetaan komponen UI **Lowongin** ke widget native **Python + Streamlit** (tanpa backend kompleks atau komponen custom yang berat).

---

## 1. App Shell & Navigasi (`st.navigation` / `st.sidebar`)

| Elemen UI | Implementasi Streamlit | Catatan |
|---|---|---|
| Sidebar kiri (Desktop) & Drawer (Mobile) | `st.sidebar` + `st.navigation` (`st.Page`) | Di Streamlit, `st.sidebar` otomatis berubah menjadi drawer dengan tombol hamburger (`≡`) di layar mobile. |
| Logo “Lowongin” + `NLP CV Agent` | `st.sidebar.markdown(...)` atau `st.logo(...)` | Gunakan `st.logo` jika ingin ikon + teks tampil konsisten di atas navigasi. |
| Menu: Ringkasan, Analisis CV, Jelajahi Role, Riwayat | `st.navigation([page_ringkasan, page_analisis, page_role, page_riwayat])` | Menggantikan navigasi multi-halaman manual; status aktif dikelola otomatis oleh Streamlit. |
| Catatan Privasi & Profil Pengguna | `st.sidebar.info(...)` & `st.sidebar.caption(...)` di bagian bawah | Letakkan di bawah blok navigasi sidebar. |

---

## 2. Dashboard Ringkasan (`DashboardRingkasan.html` / `DashboardMobile.html`)

| Elemen UI | Implementasi Streamlit | Catatan |
|---|---|---|
| Header sapaan & tombol “Analisis CV baru” | `st.title`, `st.caption`, `st.button("Analisis CV baru", type="primary")` | Tombol bisa memanggil `st.switch_page("pages/analisis_cv.py")`. |
| Kartu unggah CV (`CV_Frontend.pdf`) | `st.file_uploader("Unggah CV kamu", type=["pdf", "png", "jpg"])` | Untuk opsi “Tempel teks CV”, gunakan `st.tabs(["Unggah File", "Tempel Teks CV"])` + `st.text_area`. |
| Pemilih target role & pengalaman | `st.selectbox` / `st.text_input` + `st.pills` (kategori) + `st.selectbox` (pengalaman) | `st.pills("Kategori", ["Frontend", "UI/UX", "Data"])` tersedia native di Streamlit 1.40+. |
| Kartu Skor Kecocokan (`78% — Cukup cocok`) | `st.metric("Skor kecocokan", "78%", "Cukup cocok")` + `st.progress(0.78)` | Menggunakan metrik & progress bar native Streamlit (tanpa chart/SVG custom). |
| Daftar Skill Terdeteksi & Gap Skill | `st.pills` / `st.markdown` badge di dalam `st.container(border=True)` | Kelompokkan dalam 2 kolom (`st.columns(2)`): Skill Terdeteksi vs. Gap Skill. |
| Rekomendasi perbaikan CV | `st.container(border=True)` + `st.markdown` bullet list | — |
| Disclaimer OCR & panduan belajar | `st.info(...)` / `st.caption(...)` | — |

---

## 3. Alur Analisis CV 3 Langkah (`AnalisisCVDesktop.html` / `AnalisisCVMobile.html`)

| Elemen UI | Implementasi Streamlit | Catatan |
|---|---|---|
| Stepper 3 langkah (Unggah → Target → Hasil) | `st.session_state["step"]` + `st.progress` atau indikator teks langkah | Hindari stepper horizontal kompleks; cukup indikator teks + tombol Lanjut/Kembali. |
| Input file / tempel teks | `st.tabs` + `st.file_uploader` / `st.text_area` | Simpan teks hasil ekstraksi (`pypdf` / `pytesseract` untuk scan) di `st.session_state`. |
| Ringkasan Laporan (Pratinjau & Cetak) | `st.expander("Pratinjau Ringkasan")` + `st.download_button("Unduh Ringkasan (.txt / .md)", ...)` | Untuk laporan siap unduh di Streamlit, `st.download_button` adalah pola paling ringan dan reliabel. |

---

## 4. Jelajahi Role (`JelajahiRoleDesktop.html` / `JelajahiRoleMobile.html`)

| Elemen UI | Implementasi Streamlit | Catatan |
|---|---|---|
| Pencarian & filter kategori | `st.text_input("Cari role...")` + `st.pills` | Filter DataFrame/list kamus role secara reaktif di Python. |
| Kartu Role (Frontend Developer, UI/UX, Data Analyst, dll.) | `st.columns(2)` + `st.container(border=True)` | Setiap kartu menampilkan ringkasan skill wajib, level, dan tombol `st.button("Analisis dengan role ini")`. |

---

## 5. Riwayat Analisis (`RiwayatAnalisisDesktop.html` / `RiwayatAnalisisMobile.html`)

| Elemen UI | Implementasi Streamlit | Catatan |
|---|---|---|
| Daftar riwayat analisis | `st.dataframe` (desktop) atau loop `st.container(border=True)` (responsif) | Simpan riwayat sementara di `st.session_state` atau file JSON/SQLite lokal ringan. |
| Aksi buka ulang hasil | `st.button("Lihat hasil", key=...)` | Muat ulang data analisis dari `st.session_state` dan pindah ke halaman hasil. |

---

## 6. Styling & Tema (`DESIGN.md` → `.streamlit/config.toml`)

```toml
[theme]
base = "light"
primaryColor = "#1F108E"
backgroundColor = "#F8F9FF"
secondaryBackgroundColor = "#F3F6FC"
textColor = "#0B1C30"
font = "sans serif"
```
