"""Pengukuran running time, jumlah perbandingan, kedalaman rekursi, dan format angka."""

import gc
import random
import time

SEED = 42


def number(value, decimals=0):
    """Format angka Indonesia: 1.234,5"""
    return f"{value:,.{decimals}f}".translate(str.maketrans(",.", ".,"))


def run_timed(sort, data, key, choose_pivot):
    """Jalankan sekali. Mengembalikan (hasil terurut, running time dalam ms)."""
    work = data.copy()  # penyalinan tidak ikut dihitung
    random.seed(SEED)  # pivot acak identik untuk kedua versi
    gc.disable()
    try:
        start = time.perf_counter()
        sort(work, key, choose_pivot)
        elapsed = time.perf_counter() - start
    finally:
        gc.enable()
    return work, elapsed * 1000


def count_work(sort, data, key, choose_pivot):
    """Jumlah perbandingan dan kedalaman pohon rekursi, dihitung di luar pengukuran waktu.

    choose_pivot dipanggil sekali per partisi, jadi cukup dibungkus untuk mencatat
    batas (low, high) tanpa mengotori kode algoritmanya.
    """
    comparisons = 0
    max_depth = 0
    open_ranges = []  # batas high dari sub-array yang sedang "terbuka"

    def recorder(rows, low, high, column):
        nonlocal comparisons, max_depth
        comparisons += high - low
        while open_ranges and low > open_ranges[-1]:
            open_ranges.pop()
        open_ranges.append(high)
        max_depth = max(max_depth, len(open_ranges))
        return choose_pivot(rows, low, high, column)

    random.seed(SEED)
    sort(data.copy(), key, recorder)
    return comparisons, max_depth
