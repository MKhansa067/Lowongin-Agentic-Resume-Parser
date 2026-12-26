# Paket Google Colab Lowongin

Copy folder `colab/` ke:

```text
/content/drive/MyDrive/Colab_Notebooks/NLP/UAS/
```

Buka `evaluasi_lowongin_colab.ipynb` dari Google Drive, lalu jalankan cell berurutan.

## Struktur Drive

```text
UAS/
├── colab/
│   ├── evaluasi_lowongin_colab.ipynb
│   └── README.md
└── repository/                 # dibuat otomatis oleh notebook
    ├── data/
    ├── assets/evaluation/
    └── evaluate.py
```

Notebook otomatis:

1. mount Google Drive;
2. clone repository GitHub jika belum ada;
3. pull perubahan terbaru jika repository sudah ada;
4. instal `requirements-evaluation.txt`;
5. menjalankan evaluasi 10 CV dengan rule-based, semantic, dan hybrid;
6. menyimpan CSV metrik, prediksi, ranking, dan confusion matrix;
7. menjalankan Gemini reviewer jika `GEMINI_API_KEY` ada di Colab Secrets.

Model `paraphrase-multilingual-MiniLM-L12-v2` diunduh otomatis oleh `sentence-transformers`. Jangan membuat folder model atau upload cache model ke GitHub.

Output ada di:

```text
/content/drive/MyDrive/Colab_Notebooks/NLP/UAS/repository/assets/evaluation/
```

Gemini hanya reviewer rekomendasi. Ranking hybrid tetap hasil utama. Jangan masukkan API key ke cell atau file.
