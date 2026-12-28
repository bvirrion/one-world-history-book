import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(n):
    return list(csv.DictReader(open(OUT / (n + ".csv"))))


def test_cargo():
    p = [float(r["pieces"]) for r in rows("cargo")]
    assert p == [55000, 2500, 900, 300, 200] and sum(p) < 60000


def test_missions():
    n = [float(r["n"]) for r in rows("missions")]
    assert n == [11, 3, 1, 2, 3, 0, 1, 1] and sum(n) == 22
