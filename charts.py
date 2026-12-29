"""Gambar grafik laporan dari results/benchmark.csv."""

import csv
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from metrics import number

RESULTS = Path(__file__).parent / "results"
INK, MUTED, GRID = "#191919", "#666666", "#e4e4e4"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
KEY = "MonthlyCharges"

plt.rcParams.update(
    {
        "font.size": 10,
        "text.color": INK,
        "axes.labelcolor": MUTED,
        "axes.edgecolor": GRID,
        "axes.grid": True,
        "axes.axisbelow": True,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "legend.frameon": False,
        "savefig.dpi": 200,
    }
)


def load_series():
    """{(kolom, urutan, pivot, algoritma): ([n], [waktu_ms])}"""
    series = defaultdict(lambda: ([], []))
    with open(RESULTS / "benchmark.csv", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            sizes, times = series[row["kolom"], row["urutan_data"], row["pivot"], row["algoritma"]]
            sizes.append(int(row["n"]))
            times.append(float(row["waktu_ms"]))
    return series


def draw_iterative_vs_recursive(series):
    fig, ax = plt.subplots(figsize=(7.2, 4.4), layout="constrained")
    # Kedua kurva hampir berimpit, jadi dibedakan juga lewat bentuk marker dan garis.
    styles = {
        "Iteratif": dict(color=BLUE, linewidth=2, marker="o", markersize=10),
        "Rekursif": dict(color=ORANGE, linewidth=2, marker="s", markersize=5.5, linestyle=(0, (4, 3))),
    }
    offsets = {"Iteratif": 9, "Rekursif": -9}
    for name, style in styles.items():
        sizes, times = series[KEY, "Acak", "Tengah", name]
        ax.plot(sizes, times, label=name, markeredgecolor="white", markeredgewidth=1, **style)
        ax.annotate(
            f"{name} {number(times[-1], 2)} ms",
            (sizes[-1], times[-1]),
            xytext=(12, offsets[name]),
            textcoords="offset points",
            va="center",
        )
    ax.set_xticks(sizes, [number(n) for n in sizes])
    ax.tick_params(axis="x", labelsize=9)
    ax.set_xlim(-180, 6350)
    ax.set_ylim(0)
    ax.set_xlabel("Ukuran input n (pelanggan)")
    ax.set_ylabel("Running time (ms)")
    ax.legend(loc="upper left")
    ax.set_title(
        "Running time Quick Sort iteratif dan rekursif\n", loc="left", fontsize=12, fontweight="bold"
    )
    ax.text(0, 1.03, f"{KEY}, data acak, pivot tengah", transform=ax.transAxes, color=MUTED)
    fig.savefig(RESULTS / "grafik_iteratif_vs_rekursif.png")
    plt.close(fig)


def draw_pivot_strategies(series):
    pivots = ("Awal", "Tengah", "Acak", "Median-of-three")
    orders = {"Acak": (BLUE, "o"), "Hampir terurut": (ORANGE, "s"), "Terurut": (AQUA, "^")}
    fig, axes = plt.subplots(2, 4, figsize=(10.5, 5.8), sharex=True, sharey=True, layout="constrained")
    for row, algorithm in zip(axes, ("Iteratif", "Rekursif")):
        for ax, pivot in zip(row, pivots):
            for order, (color, marker) in orders.items():
                sizes, times = series[KEY, order, pivot, algorithm]
                ax.plot(
                    sizes, times, color=color, marker=marker, label=f"Data {order.lower()}",
                    linewidth=2, markersize=6.5, markeredgecolor="white", markeredgewidth=0.8,
                )
            ax.set_xscale("log")
            ax.set_yscale("log")
            ax.minorticks_off()
            ax.set_xticks([100, 1000, 5000], ["100", "1.000", "5.000"])
            ax.set_yticks([0.1, 1, 10, 100, 1000], ["0,1", "1", "10", "100", "1.000"])
        row[0].set_ylabel(f"{algorithm}\nRunning time (ms)")
    for ax, pivot in zip(axes[0], pivots):
        ax.set_title(f"Pivot {pivot[0].lower() + pivot[1:]}", fontsize=10.5, fontweight="bold")
    fig.supxlabel(f"Ukuran input n (skala log), kolom {KEY}", fontsize=10, color=MUTED)
    handles, labels = axes[0][0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside upper center", ncols=3)
    fig.savefig(RESULTS / "grafik_strategi_pivot.png")
    plt.close(fig)


if __name__ == "__main__":
    data = load_series()
    draw_iterative_vs_recursive(data)
    draw_pivot_strategies(data)
    print(f"Grafik disimpan di {RESULTS}")
