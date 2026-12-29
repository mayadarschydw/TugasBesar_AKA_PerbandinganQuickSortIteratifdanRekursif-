"""Program demo di terminal. Jalankan: python main.py"""

import statistics

from dataset import KEYS, ORDERS, load_customers, make_input, with_value
from metrics import count_work, number, run_timed
from pivots import PIVOTS
from quicksort import ALGORITHMS

RUNS = 3  # waktu yang ditampilkan adalah median dari 3 kali jalan
PREVIEW = 5  # banyak baris yang ditampilkan dari awal dan akhir data
BOTH = "Keduanya"


def ask_choice(title, options, default):
    """Tampilkan pilihan bernomor. Enter kosong berarti memakai default."""
    options = list(options)
    print(f"\n{title}")
    for index, option in enumerate(options, start=1):
        print(f"  {index}. {option}")
    choice = ask_number("Pilih", 1, len(options), options.index(default) + 1)
    return options[choice - 1]


def ask_number(label, low, high, default):
    while True:
        answer = input(f"{label} ({low}-{high}) [{default}]: ").strip()
        if not answer:
            return default
        if answer.isdecimal() and low <= int(answer) <= high:
            return int(answer)
        print(f"Masukkan angka {low} sampai {high}.")


def print_rows(rows, key):
    print(f"  {'No':>5}  {'customerID':<12}{key:>15}")
    for position, row in enumerate(rows, start=1):
        if position <= PREVIEW or position > len(rows) - PREVIEW:
            print(f"  {position:>5}  {row['customerID']:<12}{number(row[key], 2):>15}")
        elif position == PREVIEW + 1:
            print("    ...")


def run_algorithm(name, data, key, choose_pivot):
    """Mengembalikan (hasil terurut, median waktu ms, jumlah perbandingan, kedalaman)."""
    sort = ALGORITHMS[name]
    runs = [run_timed(sort, data, key, choose_pivot) for _ in range(RUNS)]
    comparisons, depth = count_work(sort, data, key, choose_pivot)
    return runs[-1][0], statistics.median(ms for _, ms in runs), comparisons, depth


def run_demo(customers):
    algorithm = ask_choice("Algoritma", [*ALGORITHMS, BOTH], BOTH)
    key = ask_choice("Urutkan berdasarkan", KEYS, KEYS[0])
    max_n = len(with_value(customers, key))
    print()
    n = ask_number("Jumlah pelanggan", 1, max_n, 1000)
    order = ask_choice("Kondisi data awal", ORDERS, ORDERS[0])
    pivot = ask_choice("Strategi pivot", PIVOTS, "Tengah")

    data = make_input(customers, n, order, key)
    print("\nData sebelum diurutkan")
    print_rows(data, key)

    summary = []
    for name in ALGORITHMS if algorithm == BOTH else [algorithm]:
        result, elapsed, comparisons, depth = run_algorithm(name, data, key, PIVOTS[pivot])
        print(f"\nHasil {name.lower()}")
        print_rows(result, key)
        summary.append((name, number(elapsed, 3), number(comparisons), number(depth)))

    print(f"\nRingkasan: {key}, n = {number(n)}, data {order.lower()}, pivot {pivot.lower()}")
    print(f"  {'Algoritma':<11}{'Waktu (ms)':>12}{'Perbandingan':>15}{'Kedalaman':>12}")
    for name, elapsed, comparisons, depth in summary:
        print(f"  {name:<11}{elapsed:>12}{comparisons:>15}{depth:>12}")


def main():
    print("Quick Sort Pelanggan Telco")
    customers = load_customers()
    while True:
        run_demo(customers)
        if input("\nUrutkan lagi? (y/n) [n]: ").strip().lower() != "y":
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")
