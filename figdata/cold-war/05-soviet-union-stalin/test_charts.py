"""Checks of the tables of chapter 5."""
import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(name):
    return list(csv.DictReader(open(OUT / f"{name}.csv")))


def test_men():
    r = {int(float(x["year"])): x for x in rows("men")}
    assert float(r[1980]["RUS"]) < float(r[1965]["RUS"])
    assert float(r[1986]["RUS"]) > float(r[1984]["RUS"]) + 2
    assert all(float(r[1980][c]) > float(r[1965][c]) + 3 for c in ("USA", "FIN", "JPN"))


def test_emigration_total():
    r = rows("emigration")
    assert [int(float(x["year"])) for x in r] == list(range(1971, 1989))
    total = sum(float(x["israel"]) + float(x["others"]) for x in r)
    assert 285 < total < 292  # the author gives about 291,000 for 1970-1988
    assert 160 < sum(float(x["israel"]) for x in r) < 165
