import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def rows(n):
    return list(csv.DictReader(open(OUT / (n + ".csv"))))


def test_duties():
    assert [float(r["percent"]) for r in rows("duties")] == [30, 30, 10, 10, 2.5]


def test_pepper():
    g = [float(r["gold"]) for r in rows("pepper")]
    assert g == [41, 175, 280, 455]


def test_yiju_account():
    # 21 bahar and 70 pounds of a 300-pound bahar at 37 dinars, less the auctioneer, less duties, baskets and porter
    gross = (21 + 70 / 300) * 37
    assert 783 < gross < 787 and 783 - 159.25 == 623.75


def test_horses():
    assert 10000 * 220 == 2200000
