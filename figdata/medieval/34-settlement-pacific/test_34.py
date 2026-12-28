import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_peak():
    r = list(csv.DictReader(open(OUT / "peak.csv")))
    assert len(r) == 7
    assert all(float(x["low"]) <= float(x["high"]) for x in r)
    assert float(r[0]["high"]) == 3000 and float(r[-1]["high"]) == 17500


def test_map():
    assert (OUT / "pacific.tex").stat().st_size > 5000
