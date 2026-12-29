# Quick Sort Iteratif dan Rekursif pada Data Pelanggan Telco

Mengurutkan pelanggan berdasarkan `MonthlyCharges` atau `TotalCharges` dengan dua versi Quick Sort, lalu membandingkan running time-nya pada beberapa ukuran input, kondisi data, dan strategi pivot.

## Menjalankan

Butuh Python 3.11 ke atas.

```bash
pip install -r requirements.txt   # hanya untuk grafik dan test
python main.py            # program demo di terminal
python benchmark.py       # ukur ulang running time, sekitar 2 menit
python charts.py          # gambar ulang grafik dari hasil benchmark
python -m pytest          # uji kebenaran algoritma
```

## Isi repo

| File | Isi |
|---|---|
| `quicksort.py` | Partisi Lomuto, Quick Sort rekursif, Quick Sort iteratif |
| `pivots.py` | Strategi pivot: awal, tengah, acak, median-of-three |
| `dataset.py` | Membaca CSV dan menyusun input acak, hampir terurut, terurut |
| `metrics.py` | Mengukur waktu, jumlah perbandingan, kedalaman partisi, dan format angka |
| `benchmark.py` | Menjalankan semua kombinasi ke `results/benchmark.csv` |
| `charts.py` | Membuat grafik di `results/` |
| `main.py` | Program demo di terminal |

## Cara pengukuran

- Ukuran input: 100, 500, 1.000, 2.500, 5.000 pelanggan.
- "Hampir terurut" berarti data terurut yang 1% pasang elemennya ditukar secara acak.
- Tiap angka waktu adalah rata-rata dari 5 sampel pelanggan. Waktu tiap sampel adalah median dari 15 kali jalan (n sampai 1.000) atau 3 kali jalan (n di atas 1.000).
- `perbandingan` adalah rata-rata 5 sampel, `kedalaman_maks` adalah nilai terbesarnya.

## Dataset

Telco Customer Churn dari Kaggle, file `telco_data.csv`, 7.043 pelanggan dan 21 kolom: https://www.kaggle.com/datasets/jethwaaatmik/telco-customer-churn-dataset

Sebagian sel di file ini kosong: 1.500 di `MonthlyCharges` dan 11 di `TotalCharges`. Pelanggan yang kolom pengurutannya kosong tidak diikutkan, jadi tersisa 5.543 pelanggan untuk `MonthlyCharges` dan 7.032 untuk `TotalCharges`. Nilainya tidak diisi rata-rata atau 0 karena itu menambah duplikat buatan dan mengubah perilaku Quick Sort.
