"""Numbers of the text and the exercises of the chapter on the world after the plague."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows():
    return {int(x["year"]): x for x in csv.DictReader((HERE / "out/income.csv").open())}


def test_income():
    r = rows()
    assert 1.4 < int(r[1505]["holland"]) / int(r[1505]["england"]) or int(r[1505]["holland"]) > int(r[1505]["england"])
    assert int(r[1405]["poland"]) < 0.6 * int(r[1405]["england"])
    assert int(r[1505]["china"]) < int(r[1405]["china"])


def test_poll_tax():
    assert 1355000 - 896000 == 459000 and round(459 / 1355 * 100) == 34


def test_census():
    assert round(60545812 / 10652870, 1) == 5.7


def test_lijia():
    assert 10 + 10 * 10 == 110


def test_soldier():
    assert round((1.21 / 0.90 - 1) * 100) == 34 and round((1.21 - 0.71) / 1.21 * 100) == 41
