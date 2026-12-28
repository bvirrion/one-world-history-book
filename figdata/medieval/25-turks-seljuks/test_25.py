import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_shares():
    r = [float(x["share"]) for x in csv.DictReader(open(OUT / "hearths.csv"))]
    assert r[0] == 30.7 and len(r) == 5 and r == sorted(r, reverse=True)
