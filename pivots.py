"""Strategi pemilihan pivot. Setiap fungsi mengembalikan indeks pivot."""

import random


def first(data, low, high, key):
    return low


def middle(data, low, high, key):
    return (low + high) // 2


def random_pivot(data, low, high, key):
    return random.randint(low, high)


def median_of_three(data, low, high, key):
    """Indeks dari nilai tengah di antara elemen awal, tengah, dan akhir."""
    mid = (low + high) // 2
    a, b, c = data[low][key], data[mid][key], data[high][key]
    if a <= b <= c or c <= b <= a:
        return mid
    if b <= a <= c or c <= a <= b:
        return low
    return high


PIVOTS = {
    "Awal": first,
    "Tengah": middle,
    "Acak": random_pivot,
    "Median-of-three": median_of_three,
}
