"""Quick Sort untuk data pelanggan, versi rekursif dan iteratif.

Kedua versi memakai fungsi partition() yang sama dan mengolah sub-array dalam
urutan yang sama (kiri dulu). Jadi selisih running time murni berasal dari cara
mengingat sub-array: call stack (rekursif) atau list biasa (iteratif).
"""

import sys


def partition(data, low, high, key, choose_pivot):
    """Partisi Lomuto pada data[low..high]. Mengembalikan posisi akhir pivot.

    Operasi dasar: perbandingan data[j][key] < pivot_value,
    dijalankan tepat (high - low) kali.
    """
    pivot_index = choose_pivot(data, low, high, key)
    data[pivot_index], data[high] = data[high], data[pivot_index]
    pivot_value = data[high][key]

    # Invarian: data[low..boundary-1] < pivot, data[boundary..j-1] >= pivot
    boundary = low
    for j in range(low, high):
        if data[j][key] < pivot_value:
            data[boundary], data[j] = data[j], data[boundary]
            boundary += 1

    data[boundary], data[high] = data[high], data[boundary]
    return boundary


def quick_sort_recursive(data, key, choose_pivot):
    """Urutkan data (in-place, ascending) secara rekursif."""
    # Kasus terburuk butuh kedalaman rekursi n, sedangkan batas bawaan Python 1000.
    # Batas dikembalikan lagi supaya bagian lain program tidak terpengaruh.
    old_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(max(old_limit, len(data) + 1000))
    try:
        _sort_range(data, 0, len(data) - 1, key, choose_pivot)
    finally:
        sys.setrecursionlimit(old_limit)


def _sort_range(data, low, high, key, choose_pivot):
    if low >= high:
        return
    p = partition(data, low, high, key, choose_pivot)
    _sort_range(data, low, p - 1, key, choose_pivot)
    _sort_range(data, p + 1, high, key, choose_pivot)


def quick_sort_iterative(data, key, choose_pivot):
    """Urutkan data (in-place, ascending) secara iteratif dengan stack eksplisit."""
    stack = [(0, len(data) - 1)]
    while stack:
        low, high = stack.pop()
        if low >= high:
            continue
        p = partition(data, low, high, key, choose_pivot)
        # Kanan di-push dulu supaya kiri diproses dulu, sama seperti versi rekursif.
        stack.append((p + 1, high))
        stack.append((low, p - 1))


ALGORITHMS = {
    "Iteratif": quick_sort_iterative,
    "Rekursif": quick_sort_recursive,
}
