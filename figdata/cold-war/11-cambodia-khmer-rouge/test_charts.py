"""Checks of the tables of chapter 11."""
import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(name):
    return list(csv.DictReader(open(OUT / f"{name}.csv")))


def test_ranges_are_ordered():
    assert all(float(r["low"]) <= float(r["high"]) for r in rows("estimates"))


def test_simulation_range_holds_most_single_estimates():
    r = {int(float(x["pos"])): float(x["best"]) for x in rows("estimates")}
    lo, hi = 1.2, 2.76
    assert sum(lo <= v <= hi for k, v in r.items() if k != 8) == 4


def test_groups_stay_below_the_list():
    # 5,609 + 4,371 + 1,751 = 11,731 with a known status; the last five bars are parts of the 1,751 or overlap
    s = {int(float(x["pos"])): float(x["prisoners"]) for x in rows("s21")}
    assert s[1] + s[2] == 9980 and s[1] + s[2] < 12273


def test_dot_of_the_simulation_is_the_median():
    r = [x for x in rows("estimates") if int(float(x["pos"])) == 8][0]
    assert abs(float(r["best"]) - 1.90) < 1e-9
    assert abs(float(r["best"]) - float(r["minus"]) - 1.2) < 1e-9 and abs(float(r["best"]) + float(r["plus"]) - 2.76) < 1e-9
