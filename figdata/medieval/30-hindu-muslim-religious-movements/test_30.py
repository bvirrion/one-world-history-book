import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(n):
    return list(csv.DictReader(open(OUT / (n + ".csv"))))


def test_temples():
    r = rows("temples")
    assert len(r) == 12 and sum(int(float(x["cases"])) for x in r) == 80
    assert max(r, key=lambda x: float(x["cases"]))["from"] == "1651"


def test_mosques():
    r = rows("mosques")
    assert len(r) == 12 and sum(int(float(x["mosques"])) for x in r) == 188
    assert [int(float(x["mid"])) for x in r][0] == 1225
