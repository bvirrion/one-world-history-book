"""Sums of Lovejoy's table and of the Florentine register; numbers of the exercises."""
import csv
from pathlib import Path

SRC = Path(__file__).resolve().parent / "src"


def rows(name):
    return list(csv.DictReader((SRC / f"{name}.csv").open()))


def test_sahara_sum():
    total = sum((int(r["end"]) - int(r["start"])) * int(r["people"]) for r in rows("sahara"))
    assert total == 4_270_000


def test_florence():
    assert sum(int(r["people"]) for r in rows("florence")) == 339
    assert round(259 / 339 * 100) == 76 and round(26 / 339 * 100) == 8


def test_genoa():
    assert 44 + 182 == 226 and round(182 / 226 * 100) == 81


def test_caravans():
    assert 5500 / 600 > 9 and 5500 / 600 < 10


def test_zanj_king():
    assert 30 + 160 + 20 == 210 and 3000 / 210 < 15
