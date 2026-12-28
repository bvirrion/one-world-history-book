"""Checks of the tables of chapter 4."""
import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(name):
    return list(csv.DictReader(open(OUT / f"{name}.csv")))


def test_leavers_sum():
    r = rows("leavers")
    assert [int(float(x["year"])) for x in r] == list(range(1949, 1962))
    assert 2.70e6 < sum(float(x["people"]) for x in r) < 2.75e6


def test_men_hungary_falls():
    r = {int(float(x["year"])): x for x in rows("men")}
    assert float(r[1989]["HUN"]) < float(r[1960]["HUN"])
    assert float(r[1989]["AUT"]) > float(r[1960]["AUT"]) + 6
