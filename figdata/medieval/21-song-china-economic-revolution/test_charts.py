import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(name):
    return list(csv.DictReader(open(OUT / (name + ".csv"))))


def test_registers():
    r = rows("registers")
    assert float(r[-1]["mhouse"]) == 20.9 and float(r[0]["mhouse"]) == 7.4
    assert all(1.4 < float(x["ratio"]) < 2.4 for x in r)


def test_coins():
    c = {x["year"]: float(x["millions"]) for x in rows("coins")}
    assert c["1080"] == max(c.values()) and 15 < c["1080"] / c["750"] < 16
