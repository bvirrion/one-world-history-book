"""Checks of the tables of chapter 9."""
import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(name):
    return list(csv.DictReader(open(OUT / f"{name}.csv")))


def test_ranges_are_ordered():
    for r in rows("tolls"):
        assert float(r["low"]) <= float(r["high"])


def test_official_civilians_exceed_soldiers():
    t = {int(float(r["pos"])): float(r["low"]) for r in rows("tolls")}
    assert t[2] > t[1]


def test_north_loss_between_censuses():
    lost = 9368592 - 7425939
    assert round(lost / 1e6, 1) == 1.9 and round(100 * lost / 9368592) == 21
    assert round((9368592 - 8491000) / 1e6, 1) == 0.9
