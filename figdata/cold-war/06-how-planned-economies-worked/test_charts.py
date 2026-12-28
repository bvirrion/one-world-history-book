"""Checks of the tables of chapter 6."""
import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(name):
    return list(csv.DictReader(open(OUT / f"{name}.csv")))


def test_cars_within_totals():
    r = rows("cars1932")
    assert sum(float(x["first"]) for x in r) <= 500
    assert sum(float(x["final"]) for x in r) <= 212
    assert sum(float(x["delivered"]) for x in r) <= 242


def test_worker_falls_after_1960():
    r = rows("worker")
    assert all(float(r[-1][c]) < float(r[1][c]) for c in ("gdr", "cs", "pl"))


def test_gdppc_order():
    r = {int(float(x["year"])): x for x in rows("gdppc")}
    assert float(r[1950]["SUN"]) > float(r[1950]["JPN"])
    assert float(r[1989]["SUN"]) < float(r[1989]["ITA"]) / 2
    growth = (float(r[1989]["KOR"]) / float(r[1954]["KOR"])) ** (1 / 35) - 1
    assert 0.065 < growth < 0.067


def test_growth_factors_of_the_caption():
    r = {int(float(x["year"])): x for x in rows("gdppc")}
    want = {"SUN": 2.5, "USA": 2.4, "MEX": 2.7, "ITA": 4.6, "JPN": 9.3, "KOR": 12.8}
    for c, f in want.items():
        assert round(float(r[1989][c]) / float(r[1950][c]), 1) == f
