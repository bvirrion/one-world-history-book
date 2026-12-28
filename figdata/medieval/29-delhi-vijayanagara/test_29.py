import csv
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_grain():
    r = {x["grain"]: x for x in csv.DictReader(open(OUT / "grain.csv"))}
    assert list(r) == ["wheat", "barley", "chickpeas"]
    assert float(r["wheat"]["Alauddin"]) == 7.5 and float(r["wheat"]["Muhammad"]) == 12 and float(r["wheat"]["Firuz"]) == 8


def test_umari_conversion():
    # 1 hashtkani dirham = 32 fals, 1 jital = 4 fals; wheat 1 1/2, barley 1, peas 1/2 hashtkani a man
    r = {x["grain"]: float(x["Muhammad"]) for x in csv.DictReader(open(OUT / "grain.csv"))}
    assert [r["wheat"], r["barley"], r["chickpeas"]] == [1.5 * 32 / 4, 32 / 4, 0.5 * 32 / 4]


def test_man_weight():
    assert 11.8 < 70 * 40 * 4.25 / 1000 < 70 * 40 * 4.69 / 1000 < 13.2
