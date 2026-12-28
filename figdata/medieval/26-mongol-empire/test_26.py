import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_notes():
    r = {x["year"]: float(x["million"]) for x in csv.DictReader(open(OUT / "notes.csv"))}
    assert len(r) == 70 and r["1260"] == 0.073 and r["1276"] == 1.42 and r["1302"] == 10.0
    assert 36 < r["1310"] < 36.5 and max(v for k, v in r.items() if k != "1310") < 12


def test_households():
    r = {x["year"]: float(x["north"]) for x in csv.DictReader(open(OUT / "households_north.csv"))}
    assert round(100 * r["1235"] / r["1207"]) == 11
