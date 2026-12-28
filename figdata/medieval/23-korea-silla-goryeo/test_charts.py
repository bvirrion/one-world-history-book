import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(name):
    return list(csv.DictReader(open(OUT / (name + ".csv"))))


def test_village():
    r = rows("village")
    assert sum(int(x["men"]) for x in r) == 44 and sum(int(x["women"]) for x in r) == 73


def test_houses():
    f = [int(x["feet"]) for x in rows("houses")]
    assert f == [24, 21, 18, 15]
