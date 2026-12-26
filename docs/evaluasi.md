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

## Kesimpulan yang diharapkan

Rule matching memberi evidence yang dapat diverifikasi. Embedding membantu menangkap kemiripan makna. Gabungan keduanya memberi hasil yang lebih berguna untuk aplikasi, tetapi tetap membutuhkan evaluasi berlabel sebelum dianggap akurat.
