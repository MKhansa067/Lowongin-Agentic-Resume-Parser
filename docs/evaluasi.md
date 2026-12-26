# Rencana Evaluasi Lowongin

## Tujuan

Membandingkan baseline rule-based dengan semantic matching pretrained pada pasangan CV-role berlabel.

## Dataset

Gunakan dataset kecil yang dianonimkan atau sintetis, dengan label skill cocok/gap dan role target. Jangan memasukkan CV pribadi.

Contoh kolom:

```text
cv_id,role,skill,label
cv-001,Frontend Developer,React,1
cv-001,Frontend Developer,SQL,0
```

## Eksperimen

1. Rule-based alias matching.
2. Pretrained `paraphrase-multilingual-MiniLM-L12-v2`.
3. Gabungan rule evidence dan semantic matching.

Laporkan precision, recall, dan F1 micro untuk klasifikasi skill multi-label. Untuk ranking, tambahkan Precision@K bila jumlah sampel memadai.

## Ablation minimum

| Konfigurasi | Semantic | Rule evidence |
|---|---:|---:|
| A | Tidak | Ya |
| B | Ya | Tidak |
| C | Ya | Ya |

Isi nilai metrik hanya setelah eksperimen benar-benar dijalankan. Jangan mengarang angka.

## Notebook

Notebook Colab ada di `notebooks/evaluasi_lowongin.ipynb`. Evaluasi default memakai 10 CV sintetis dan menyimpan:

```text
assets/evaluation/predictions.csv
assets/evaluation/metrics.csv
assets/evaluation/ranking_10_cv.csv
assets/evaluation/confusion_matrices.json
```

Jalankan lokal dengan:

```powershell
py -m pip install -r requirements-evaluation.txt
py evaluate.py
```

Notebook wajib dijalankan ulang sebelum angka hasil ditulis ke dokumen ini. Jangan mengarang metrik.

## Review Gemini opsional

Setelah hybrid ranking selesai, reviewer Gemini dapat membaca ranking, skill cocok, dan skill gap untuk memberi rekomendasi akhir terstruktur. Gemini bukan pengganti evaluator lokal dan bukan pengambil keputusan perekrutan.

Kategori output:

```text
prioritas_utama
layak_dipertimbangkan
perlu_review_manusia
belum_cocok
```

API key hanya disimpan di Colab Secrets dengan nama `GEMINI_API_KEY` atau Streamlit Secrets. Jangan commit API key, teks CV pribadi, atau respons Gemini yang memuat data sensitif.

Reviewer memakai evidence yang dikirim sistem. Reviewer tidak boleh mengarang skill atau memakai atribut sensitif. Jika API key tidak tersedia atau output tidak valid, ranking hybrid tetap menjadi hasil akhir aplikasi.

## Kesimpulan yang diharapkan

Rule matching memberi evidence yang dapat diverifikasi. Embedding membantu menangkap kemiripan makna. Gabungan keduanya memberi hasil yang lebih berguna untuk aplikasi. Gemini hanya memberi lapisan review dan penjelasan terakhir setelah hasil lokal, dengan review manusia untuk kasus tidak pasti.
