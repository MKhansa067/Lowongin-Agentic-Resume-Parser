# Flowchart CV Matcher Agent

## Flowchart

```mermaid
flowchart TD
    A[Mulai: pengguna buka aplikasi Streamlit] --> B[Unggah CV: PDF atau gambar]
    B --> C{Format file?}
    C -->|PDF| D[PyMuPDF: ekstrak teks]
    C -->|JPG/PNG atau PDF scan| E[PaddleOCR: OCR teks]
    D --> F{Teks cukup terbaca?}
    E --> F
    F -->|Tidak| G[Minta pengguna unggah ulang atau koreksi teks]
    G --> B
    F -->|Ya| H[Normalisasi teks CV]
    H --> I[Ekstrak skill, pengalaman, dan pendidikan]
    I --> J[Model embedding multilingual-e5-small: representasi semantik]
    J --> K[Pengguna pilih role atau kategori target]
    K --> L[Muat kebutuhan role: skill wajib dan tambahan]
    L --> M[Agent pilih tool pencocokan skill]
    M --> N[Hitung kecocokan semantik dan skill yang terdeteksi]
    N --> O[Urutkan role/lowongan berdasarkan skor kecocokan]
    O --> P[Temukan skill yang cocok dan skill yang masih kurang]
    P --> Q[Bangun alasan rekomendasi dan saran peningkatan CV]
    Q --> R[Tampilkan skor, bukti skill, gap, dan rekomendasi]
    R --> S{Coba role lain?}
    S -->|Ya| K
    S -->|Tidak| T[Selesai]
```

## Daftar bahan

| Bagian | Bahan | Peran |
|---|---|---|
| Antarmuka | Python + Streamlit | Unggah CV, pilih role, dan tampilkan hasil |
| PDF digital | PyMuPDF (`pymupdf`) | Ekstrak teks dari PDF yang memiliki lapisan teks |
| OCR | PaddleOCR | Ekstrak teks dari gambar dan PDF hasil scan |
| Model embedding | `intfloat/multilingual-e5-small` | Mengubah teks CV dan kebutuhan role menjadi vektor untuk pencocokan semantik lintas bahasa |
| Logika pencocokan | Cosine similarity + kamus skill | Mengukur kemiripan dan menemukan skill eksplisit; skor perlu dijelaskan, bukan dianggap sebagai keputusan perekrutan |
| Data role | JSON/CSV lokal berisi role, skill wajib, skill tambahan, dan deskripsi | Sumber kebutuhan role untuk demo; mulai dengan data kecil dan terkurasi |
| Komponen agentic | Fungsi/tool Python: `parse_cv`, `extract_skills`, `match_role`, `explain_gap` | Agen mengarahkan input ke tool yang sesuai dan menyusun hasil beberapa langkah |
| Output | Tabel hasil + skill cocok/gap + alasan | Membuat rekomendasi bisa diperiksa pengguna |
| Opsional | LLM generatif | Menulis ringkasan atau saran bahasa alami; bukan syarat parser atau pencocokan |

## Alur agent

1. Terima CV dan pilihan role dari pengguna.
2. Pilih jalur ekstraksi: PyMuPDF untuk PDF digital, PaddleOCR untuk gambar/scan.
3. Jalankan ekstraksi skill dan embedding teks.
4. Panggil tool pencocokan terhadap data role.
5. Rangkum alasan, bukti skill, dan gap; tampilkan hasil untuk ditinjau pengguna.

## Catatan implementasi

- Gunakan OCR hanya ketika teks tidak dapat diekstrak langsung dari PDF.
- Format input `multilingual-e5-small` dengan prefix `query:` untuk kebutuhan role dan `passage:` untuk teks CV/skill; uji kualitas pada contoh CV yang sudah dianonimkan.
- Mulai tanpa LLM generatif agar demo ringan dan biaya/penggunaan GPU tetap rendah.
- Jangan menyimpan CV unggahan secara permanen; hapus file sementara setelah pemrosesan dan hindari memasukkan data pribadi ke layanan eksternal.
- Skor kecocokan adalah bantuan eksplorasi, bukan penilaian kelayakan kandidat.
