"""Checks of the tables of chapter 12."""
import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(name):
    return list(csv.DictReader(open(OUT / f"{name}.csv")))


def test_camps_and_colonies_give_the_total():
    for r in rows("gulag"):
        assert abs(float(r["camps"]) + float(r["colonies"]) - float(r["total"])) < 0.01


def test_sectors_count_some_twice():
    # 2.561 million in the ministry's own total for 1950; the main rows add up to more
    assert sum(float(r["prisoners"]) for r in rows("sectors")) > 2561
