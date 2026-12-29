"""Ukur kedua versi Quick Sort pada semua kombinasi, simpan ke results/benchmark.csv."""

import csv
import itertools
import statistics
from pathlib import Path

from dataset import KEYS, ORDERS, load_customers, make_input
from metrics import count_work, run_timed
from pivots import PIVOTS
from quicksort import ALGORITHMS

# Maksimal 5.543 karena 1.500 MonthlyCharges kosong. 500->1000 dan 2500->5000 untuk uji penggandaan n.
SIZES = (100, 500, 1000, 2500, 5000)
SAMPLE_SEEDS = (1, 2, 3, 4, 5)  # tiap kasus dirata-rata dari 5 sampel pelanggan berbeda
OUTPUT = Path(__file__).parent / "results" / "benchmark.csv"


def median_times(data, key, choose_pivot, repeats):
    """Median waktu tiap versi. Versinya dijalankan bergantian supaya gangguan OS terbagi rata."""
    times = {name: [] for name in ALGORITHMS}
    expected = sorted(row[key] for row in data)
    for _ in range(repeats):
        for name, sort in ALGORITHMS.items():
            result, elapsed = run_timed(sort, data, key, choose_pivot)
            if [row[key] for row in result] != expected:
                raise AssertionError(f"Hasil {name} tidak terurut")
            times[name].append(elapsed)
    return {name: statistics.median(values) for name, values in times.items()}


def benchmark_case(samples, key, choose_pivot, repeats):
    """Satu baris hasil per versi untuk satu kombinasi input."""
    times = [median_times(data, key, choose_pivot, repeats) for data in samples]
    for name, sort in ALGORITHMS.items():
        work = [count_work(sort, data, key, choose_pivot) for data in samples]
        yield {
            "algoritma": name,
            "waktu_ms": round(statistics.mean(sample[name] for sample in times), 4),
            "perbandingan": round(statistics.mean(comparisons for comparisons, _ in work)),
            "kedalaman_maks": max(depth for _, depth in work),
        }


def main():
    customers = load_customers()
    rows = []
    for key, order in itertools.product(KEYS, ORDERS):
        for n in SIZES:
            samples = [make_input(customers, n, order, key, seed) for seed in SAMPLE_SEEDS]
            # Input kecil selesai dalam mikrodetik, jadi perlu lebih banyak ulangan.
            repeats = 15 if n <= 1000 else 3
            for pivot_name, choose_pivot in PIVOTS.items():
                case = {"kolom": key, "urutan_data": order, "pivot": pivot_name, "n": n}
                rows += [case | result for result in benchmark_case(samples, key, choose_pivot, repeats)]
        print(f"selesai: {key} / {order}", flush=True)

    OUTPUT.parent.mkdir(exist_ok=True)
    with open(OUTPUT, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} baris disimpan ke {OUTPUT}")


if __name__ == "__main__":
    main()
