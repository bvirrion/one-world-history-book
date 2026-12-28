import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_fields():
    v = [float(r["kha"]) for r in csv.DictReader(open(OUT / "fields.csv"))]
    assert v == [147, 650, 1315]
    assert 0.22 < v[0] / v[1] < 0.24
