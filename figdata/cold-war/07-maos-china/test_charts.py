"""Checks of the tables of chapter 7."""
import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(name):
    return list(csv.DictReader(open(OUT / f"{name}.csv")))


def test_studies_inside_ranges():
    for r in rows("studies"):
        assert float(r["low"]) <= float(r["slow"]) <= float(r["shigh"]) <= float(r["high"])


def test_life_values_printed():
    r = {int(float(x["year"])): x for x in rows("life")}
    assert round(float(r[1960]["CHN"]), 1) == 33.4
    assert round(float(r[1965]["CHN"]), 1) == 53.0
    assert round(float(r[1978]["CHN"]), 1) == 63.1
    assert round(float(r[1978]["IND"]), 1) == 52.4
