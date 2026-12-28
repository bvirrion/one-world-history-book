"""Numbers of the text and the exercises of the chapter on the Black Death."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def test_livings():
    r = {x["diocese"]: (int(x["usual"]), int(x["plague"])) for x in csv.DictReader((HERE / "src/livings.csv").open())}
    assert round(382 / 36, 1) == 10.6 and round(103 / 26) == 4
    assert min(p / u for u, p in r.values()) < 4 and max(p / u for u, p in r.values()) < 14
    assert sum(u for u, _ in r.values()) == 149 and sum(p for _, p in r.values()) == 1309


def test_derbyshire():
    assert round(77 / 108 * 100) == 71


def test_england():
    assert round((4.81 - 2.60) / 4.81 * 100) == 46


def test_florence():
    assert round((92 - 37) / 92 * 100) == 60


def test_income():
    r = {int(x["year"]): x for x in csv.DictReader((HERE / "out/income.csv").open())}
    assert int(r[1395]["england"]) > 1.2 * int(r[1335]["england"])
    assert int(r[1375]["spain"]) < 0.9 * int(r[1335]["spain"])




def test_wage():
    assert round((1.21 / 0.90 - 1) * 100) == 34
