import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def test_farm():
    with open(os.path.join(HERE, "out", "farm.csv"), encoding="utf-8") as f:
        rows = [float(r["homes"]) for r in csv.DictReader(f)]
    assert len(rows) == 8 and rows == sorted(rows, reverse=True)
    assert all(0 < v <= 100 for v in rows)
