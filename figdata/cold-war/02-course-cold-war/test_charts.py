import csv
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"


def test_orders():
    r = {int(x["year"]): x for x in csv.DictReader(open(OUT / "gdp.csv"))}
    assert len(r) == 40
    assert 3.2 < float(r[1959]["USA"]) * 1.0 < 3.4 or 3.0 < float(r[1959]["USA"]) < 3.4
    assert all(float(x["USA"]) > float(x["SUN"]) for x in r.values())
    assert 30 < float(r[1950]["ratio"]) < 45
