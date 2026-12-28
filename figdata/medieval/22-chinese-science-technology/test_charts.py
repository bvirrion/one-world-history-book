import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_powder():
    r = list(csv.DictReader(open(OUT / "powder.csv")))
    assert len(r) == 6
    for x in r:
        assert abs(float(x["saltpetre"]) + float(x["sulphur"]) + float(x["charcoal"]) - 100) < 0.3
    assert float(r[0]["charcoal"]) == 0 and 60 <= float(r[2]["saltpetre"]) < float(r[0]["saltpetre"]) < 66
