"""Checks of the tables of chapter 10."""
import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(name):
    return list(csv.DictReader(open(OUT / f"{name}.csv")))


def test_peak_year_is_1968():
    r = max(rows("usdead"), key=lambda x: float(x["dead"]))
    assert int(float(r["year"])) == 1968


def test_years_sum_close_to_total():
    s = sum(float(r["dead"]) for r in rows("usdead"))
    assert 58100 < s < 58220


def test_groups_fit_the_total():
    t = {int(float(r["pos"])): (float(r["low"]), float(r["high"])) for r in rows("dead")}
    assert all(a < b for a, b in t.values())
    assert sum(t[i][0] for i in (1, 2, 3)) >= t[4][0]
