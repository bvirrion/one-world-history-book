"""Checks of the tables of chapter 8."""
import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(name):
    return list(csv.DictReader(open(OUT / f"{name}.csv")))


def test_excess_sum_printed():
    d = {int(float(r["year"])): float(r["deaths"]) for r in rows("deaths")}
    excess = sum(d[y] - d[1957] for y in (1958, 1959, 1960, 1961))
    assert abs(excess - 26.2) < 0.05
    assert round(excess * 660 / 1000) == 17


def test_deaths_exceed_births_only_in_1960():
    d = {int(float(r["year"])): float(r["deaths"]) for r in rows("deaths")}
    b = {int(float(r["year"])): float(r["births"]) for r in rows("births")}
    assert [y for y in b if d[y] > b[y]] == [1960]
