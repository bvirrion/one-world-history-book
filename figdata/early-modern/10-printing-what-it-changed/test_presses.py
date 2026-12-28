import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    return list(csv.DictReader((HERE / "src" / name).open(encoding="utf8")))


def test_towns_in_order():
    d = rows("presses.csv")
    assert len({r["town"] for r in d}) == len(d) == 74
    years = [int(r["year"]) for r in d]
    assert years == sorted(years) and years[0] == 1460 and years[-1] == 1500


def test_output_per_year():
    d = rows("output.csv")
    per = [int(r["publications"]) / (int(r["last"]) - int(r["first"]) + 1) for r in d]
    assert [round(x) for x in per] == [265, 898, 1288]
