"""Membaca dataset Telco Customer Churn dan menyiapkan input uji."""

import csv
import random
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "telco_data.csv"
KEYS = ("MonthlyCharges", "TotalCharges")
ORDERS = ("Acak", "Hampir terurut", "Terurut")
SWAP_RATIO = 0.01  # "hampir terurut": 1% dari n pasangan ditukar posisinya


def to_number(text):
    """Ubah teks CSV jadi angka. Sel kosong jadi None."""
    text = text.strip()
    return float(text) if text else None


def load_customers(path=DATA_PATH):
    with open(path, newline="", encoding="utf-8") as file:
        return [
            {
                "customerID": row["customerID"],
                "tenure": to_number(row["tenure"]),
                "Contract": row["Contract"],
                "MonthlyCharges": to_number(row["MonthlyCharges"]),
                "TotalCharges": to_number(row["TotalCharges"]),
                "Churn": row["Churn"],
            }
            for row in csv.DictReader(file)
        ]


def with_value(customers, key):
    """Pelanggan yang nilai kolom key-nya terisi.

    Baris kosong dibuang, bukan diisi rata-rata atau 0: nilai karangan akan
    menambah duplikat buatan dan mengubah perilaku Quick Sort yang mau diukur.
    """
    return [customer for customer in customers if customer[key] is not None]


def make_input(customers, n, order, key, seed=42):
    """Ambil n pelanggan acak lalu susun sesuai skenario. Seed bikin hasil bisa diulang."""
    rng = random.Random(seed)
    sample = rng.sample(with_value(customers, key), n)
    if order == "Acak":
        return sample

    sample.sort(key=lambda customer: customer[key])
    if order == "Hampir terurut":
        for _ in range(max(1, int(n * SWAP_RATIO))):
            i, j = rng.randrange(n), rng.randrange(n)
            sample[i], sample[j] = sample[j], sample[i]
    return sample
