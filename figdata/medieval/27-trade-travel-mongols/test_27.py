import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_stages():
    r = [float(x["days"]) for x in csv.DictReader(open(OUT / "stages.csv"))]
    assert len(r) == 9 and 281 <= sum(r) <= 282


def test_horses():
    r = list(csv.DictReader(open(OUT / "horses.csv")))
    assert sum(float(x["horses"]) for x in r) + 266 == 44301 and sum(float(x["stations"]) for x in r) == 1400
