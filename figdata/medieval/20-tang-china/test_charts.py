import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(name):
    return list(csv.DictReader(open(OUT / (name + ".csv"))))


def test_registered():
    r = {x["year"]: float(x["millions"]) for x in rows("registered")}
    assert r["755"] == 52.9 and r["764"] == 16.9 and max(r.values()) == r["755"]


def test_graduates():
    g = rows("graduates")
    assert sum(int(x["total"]) for x in g) == 6640
    assert int(g[0]["first"]) == 618 and int(g[-1]["last"]) == 907
    for a, b in zip(g, g[1:]):
        assert int(b["first"]) == int(a["last"]) + 1
