# Analisis US Accidents

Dasbor web untuk menganalisis dataset **US Accidents (2016–2023)** dari Kaggle.
Unggah file CSV, pilih jenis analisis, lalu lihat negara bagian, jam, hari,
cuaca, dan tahun yang paling parah dalam bentuk grafik batang, donat, garis,
dan peta panas.

Pengolahan data berjalan **sepenuhnya di browser**, jadi file CSV tidak dikirim
ke server dan file besar tetap bisa dibaca secara bertahap (streaming).

## Fitur

- Unggah atau seret file CSV (contoh: `US_Accidents_March23.csv`)
- Mode demo dengan data simulasi 200.000 baris
- Analisis negara bagian, tingkat keparahan, jam dan hari, tren tahun dan bulan, serta cuaca
- "Parah" berarti severity 3 atau 4; peringkat persentase parah hanya memakai kategori dengan jumlah kasus cukup besar

## Struktur proyek

```
us-accidents/
├── app.py            # server Flask (menyajikan index.html)
├── index.html        # dasbor (HTML, CSS, JS dalam satu file)
├── requirements.txt  # dependensi Python
└── README.md
```

## Menjalankan secara lokal

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Buka http://localhost:5000

Alternatif tanpa Python: cukup buka `index.html` langsung di browser.

## Deploy

Untuk produksi, gunakan gunicorn:

```bash
gunicorn app:app --bind 0.0.0.0:$PORT
```

Cocok untuk Render, Railway, atau Heroku. Start command: `gunicorn app:app`.

## Dataset

Unduh dari Kaggle: *US Accidents (A Countrywide Traffic Accident Dataset)*.
Kolom yang dipakai: `Severity`, `Start_Time`, `State`, `Weather_Condition`.
