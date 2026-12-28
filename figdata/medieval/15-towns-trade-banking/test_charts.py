"""The eight taxes against Villani's round total; the bill of exchange of 1399 worked out in Barcelona pence."""
import csv
from pathlib import Path


def test_share_of_total():
    rows = list(csv.DictReader((Path(__file__).resolve().parent / "src/revenue.csv").open()))
    total = sum(float(r["florins"]) for r in rows)
    assert total == 251050
    assert total < 300000
    assert round(100 * 90200 / 300000) == 30


def test_bill_balances():
    assert 600 * (10 * 12 + 5) == 625 * 120 == 75000
    assert 75000 / 240 == 312.5
    gain = 25 / 600
    assert round(100 * gain, 1) == 4.2
    assert round(100 * gain * 3, 1) == 12.5
