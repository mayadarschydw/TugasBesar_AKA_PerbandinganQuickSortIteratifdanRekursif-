import random

import pytest

import main
import quicksort
from dataset import KEYS, ORDERS, load_customers, make_input, with_value
from metrics import count_work
from pivots import PIVOTS
from quicksort import ALGORITHMS

CUSTOMERS = load_customers()


@pytest.mark.parametrize("sort", ALGORITHMS.values(), ids=ALGORITHMS.keys())
@pytest.mark.parametrize("pivot", PIVOTS.values(), ids=PIVOTS.keys())
class TestSorting:
    @pytest.mark.parametrize("key", KEYS)
    @pytest.mark.parametrize("order", ORDERS)
    def test_telco_data(self, sort, pivot, order, key):
        data = make_input(CUSTOMERS, 1500, order, key)
        expected = sorted(row[key] for row in data)
        ids = sorted(row["customerID"] for row in data)
        sort(data, key, pivot)
        assert [row[key] for row in data] == expected
        assert sorted(row["customerID"] for row in data) == ids  # tidak ada data hilang

    @pytest.mark.parametrize(
        "values",
        [[], [5], [2, 1], [7] * 50, list(range(50, 0, -1)), [3, 1, 3, 2, 1, 3]],
        ids=["kosong", "satu", "dua", "semua-sama", "menurun", "duplikat"],
    )
    def test_edge_cases(self, sort, pivot, values):
        data = [{"v": value} for value in values]
        sort(data, "v", pivot)
        assert [row["v"] for row in data] == sorted(values)


@pytest.mark.parametrize("pivot", PIVOTS.values(), ids=PIVOTS.keys())
def test_both_versions_do_identical_work(pivot):
    data = make_input(CUSTOMERS, 2000, "Acak", "MonthlyCharges")
    work = {count_work(sort, data, "MonthlyCharges", pivot) for sort in ALGORITHMS.values()}
    assert len(work) == 1


def test_blank_values_are_excluded():
    assert len(CUSTOMERS) == 7043
    assert len(with_value(CUSTOMERS, "MonthlyCharges")) == 5543
    assert len(with_value(CUSTOMERS, "TotalCharges")) == 7032


def test_worst_case_comparisons_match_theory():
    # MonthlyCharges punya duplikat, jadi pakai nilai unik supaya n(n-1)/2 eksak.
    n = 1200
    data = [{"v": value} for value in range(n)]
    comparisons, depth = count_work(quicksort.quick_sort_iterative, data, "v", PIVOTS["Awal"])
    assert comparisons == n * (n - 1) // 2
    assert depth == n - 1


def test_plain_recursion_overflows_at_default_limit():
    data = [{"v": value} for value in range(3000)]
    with pytest.raises(RecursionError):
        quicksort._sort_range(data, 0, len(data) - 1, "v", PIVOTS["Awal"])


def test_cli_runs_and_rejects_bad_input(monkeypatch, capsys):
    # n: "abc" dan "99999" ditolak, lalu 200. Sisanya: rekursif, TotalCharges, terurut, pivot awal.
    answers = iter(["2", "2", "abc", "99999", "200", "3", "1", "n"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    main.main()
    output = capsys.readouterr().out
    assert output.count("Masukkan angka 1 sampai 7032.") == 2
    assert "Hasil rekursif" in output and "Hasil iteratif" not in output
    assert "19.900" in output  # 200 * 199 / 2 perbandingan pada kasus terburuk
