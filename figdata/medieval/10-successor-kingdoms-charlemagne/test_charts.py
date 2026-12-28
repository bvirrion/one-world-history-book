"""Ten Christmases in each decade; the rows of the arms chart rise in price."""
import csv
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"


def rows(n):
    return list(csv.DictReader((OUT / n).open()))


def test_christmas_decades_are_full():
    for r in rows("christmas.csv"):
        assert sum(int(r[k]) for k in ("aachen", "north", "saxony", "italy")) == 10


def test_arms_sorted():
    v = [int(r["solidi"]) for r in rows("arms.csv")]
    assert v == sorted(v)
