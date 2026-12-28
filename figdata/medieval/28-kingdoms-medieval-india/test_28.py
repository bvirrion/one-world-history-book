import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_villages():
    r = [(float(x["veli"]), float(x["kalam"])) for x in csv.DictReader(open(OUT / "villages.csv"))]
    assert len(r) == 22 and all(94 < k / v < 101 for v, k in r)
    assert sum(k for _, k in r) == 91030
