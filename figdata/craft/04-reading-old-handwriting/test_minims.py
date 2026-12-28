from itertools import product

from make_charts import STROKES, readings, strokes


def brute(n, letters):
    return sum(1 for k in range(1, n + 1) for w in product(letters, repeat=k) if sum(STROKES[c] for c in w) == n)


def test_against_listing():
    for n in range(1, 9):
        assert readings(n) == brute(n, "inum")
        assert readings(n, True) == brute(n, "num")


def test_words():
    assert strokes("minimum") == 15 and strokes("minimi") == 11
    assert readings(3) == 6 and readings(4) == 13 and readings(5) == 28


def test_growth():
    assert 2.1 < readings(20) / readings(19) < 2.2


def test_tribute():
    loads = 5 * 400 + 4 * 400
    assert loads == 3600 and loads * 20 == 72000 and 2 * loads * 20 == 144000


def test_dunwich():
    assert 100 + 4 * 20 - 2 == 178 and round((236 / 120 - 1) * 100) == 97
