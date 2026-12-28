"""The numbers of armies and money printed in the chapter on the crusades."""
import csv
from pathlib import Path


def test_armies():
    rows = {5 - i: float(r["thousands"]) for i, r in enumerate(csv.DictReader((Path(__file__).resolve().parent / "src/armies.csv").open()))}
    assert rows[2] == 5 + 15
    assert rows[1] == 100 + 400
    assert rows[5] / rows[4] == 5
    assert rows[1] / rows[2] == 25


def test_contract_of_1201():
    assert 4500 * 4 + (4500 + 9000 + 20000) * 2 == 85000
    assert round(100 * 34000 / 85000) == 40


def test_ransom_1100():
    assert 500 + 200 == 700
    assert 700 / (100 / 3) == 21
