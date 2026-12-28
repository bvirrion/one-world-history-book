from math import sqrt

from make_charts import draws, elections, federalist, upon
from words import GROUPS, TEXTS, count, load, shared, words


def corr(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    a, b = [i - mx for i in x], [i - my for i in y]
    return sum(i * j for i, j in zip(a, b)) / sqrt(sum(i * i for i in a) * sum(i * i for i in b))


def test_draws():
    d = draws()
    assert abs(d["p"].sum() - 100) < 0.5
    assert d["p"][0] == 5.3 and round(d["p"][6:].sum(), 1) in (4.1, 4.2)
    assert draws(200)["p"][0] == 0


def test_standard_errors():
    assert round(100 * sqrt(25 / 462 * 437 / 462 / 50), 1) == 3.2
    assert round(100 * sqrt(0.2 * 0.8 / 800), 1) == 1.4 and round(100 * sqrt(0.2 * 0.8 / 200), 1) == 2.8
    assert round(sqrt(70000)) == 265 and round(500 * sqrt(878), -2) == 14800


def test_elections():
    d = elections()
    assert list(d["unemp"]) == [3.8, 9.5, 17.2, 17.2, 14.8]
    assert round(corr(list(d["unemp"]), list(d["nsdap"])), 2) == 0.92


def test_spurious():
    brazil, sweden = [9.8, 11.8, 14.2, 18.0, 22.2], [2.14, 2.36, 2.61, 3.32, 4.05]
    assert corr(brazil, sweden) > 0.985


def test_words():
    assert words("Self-government isn't \u2018free\u2019, Free!") == ["self-government", "isn't", "free", "free"]
    n = {t: len(load(t)) for t in TEXTS}
    assert n["usa-1776"] == 1322 and n["haiti-1804"] == 1250 and n["ireland-1919"] == 401
    r = {t: count(load(t), GROUPS["right"]) for t in TEXTS}
    assert r["usa-1776"] == 10 and r["haiti-1804"] == 0 and r["liberia-1847"] == 11


def test_shared():
    us = load("usa-1776")
    v = shared(load("vietnam-1945"), us)
    assert sum(len(x.split()) for x in v) == 30 and "among these are life liberty and the pursuit of happiness" in v
    assert shared(load("korea-1919"), us) == ["liberty and the pursuit of happiness"]
    assert shared(load("india-1930"), us) == [] and shared(load("india-1930"), us, 4) != []


def test_federalist():
    d = federalist()
    assert len(d) == 85 and (d["author"] == "disputed").sum() == 12
    s = d.groupby("author")[["words", "upon", "while", "whilst"]].sum()
    assert list(s.loc["hamilton"]) == [113185, 374, 36, 1] and list(s.loc["madison"]) == [38849, 7, 0, 12]
    assert list(s.loc["disputed"]) == [24133, 3, 0, 9]
    assert upon("hamilton")["rate"].min() > 0.9 and upon("madison")["rate"].max() < 1.3
