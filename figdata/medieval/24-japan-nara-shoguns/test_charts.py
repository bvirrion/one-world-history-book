import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_population():
    r = list(csv.DictReader(open(OUT / "population.csv")))
    assert [x["year"] for x in r] == ["730", "950", "1150"]
    assert all(abs(float(x["low"]) + float(x["gap"]) - float(x["high"])) < 1e-9 for x in r)
