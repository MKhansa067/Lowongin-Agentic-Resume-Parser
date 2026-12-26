# Lowongin

NLP CV Agent untuk menganalisis kecocokan CV dengan role target.

## Fitur

- Ekstraksi teks PDF dengan `pypdf`.
- OCR gambar dengan `pytesseract` bila tersedia.
- Analisis batch sampai 10 CV, maksimal 5 MB per file.
- Custom role, skill gap, bukti CV, ranking kandidat, history, dan report.
- Semantic matching dengan pretrained model `paraphrase-multilingual-MiniLM-L12-v2`.
- Fallback rule-based bila model atau dependency belum tersedia.

## Menjalankan

```powershell
cd "D:\Tugas Kuliah\Semester 7\NLP\UAS\Lowongin"
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

Model sentence-transformers diunduh saat analisis semantic pertama. Tanpa jaringan/model, aplikasi tetap berjalan dengan pencocokan alias skill.

## Pipeline NLP

```text
CV PDF/gambar/teks
  -> ekstraksi dan normalisasi
  -> rule-based skill detection untuk bukti eksplisit
  -> pretrained multilingual embedding untuk semantic matching
  -> gabungan skor keyword 70% + semantic 30%
  -> score, skill match, gap, bukti, ranking, report
```

Semantic matching tidak membuat bukti baru. Evidence hanya berasal dari baris CV yang memuat skill secara eksplisit. Skill yang hanya cocok secara semantic diberi keterangan bahwa bukti eksplisit belum ditemukan.

## Verifikasi

```powershell
py -m py_compile app.py self_check.py
py self_check.py
```

## Batasan

- Model bukan fine-tuned pada dataset Lowongin.
- Threshold semantic bersifat heuristik dan perlu evaluasi dataset berlabel.
- Skor adalah panduan persiapan, bukan keputusan rekrutmen.
- CV hanya disimpan di session state, bukan storage permanen.
