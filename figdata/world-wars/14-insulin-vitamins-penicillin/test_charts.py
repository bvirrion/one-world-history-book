import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import life, penicillin, series, sulfa  # noqa: E402


def test_life():
    d = life().set_index("year").round(1)
    assert list(d.loc[1910]) == [54.0, 52.0, 25.0, 33.6, 32.9] and list(d.loc[1949]) == [68.1, 68.0, 38.9, 37.9, 51.1]
    g = (d.loc[1949] - d.loc[1910]).round(1)
    assert round(g.GBR) == 14 and round(g.USA) == 16 and round(g.IND) == 14 and round(g.EGY) == 4 and round(g.BRA) == 18


def test_causes():
    t, m = series("tuberculosis").set_index("year").rate, series("maternal").set_index("year").rate
    assert round(100 * (1 - t[1935] / t[1900])) == 72 and round(100 * (1 - t[1946] / t[1900])) == 81
    assert round(100 * (1 - m[1935] / m[1915])) == 4 and round(100 * (1 - m[1943] / m[1937])) == 50
    assert round(100 * (1 - m[1949] / m[1935])) == 85 and len(m) == 35
    assert round(10000 / m[1935]) == 172 and round(10000 / m[1949]) == 1111


def test_sulfa_and_penicillin():
    assert list(sulfa().width) == [15, 19, 15, 2]
    p = penicillin().units
    assert round(p[1] / p[0]) == 78 and round(p[2] / p[1], 1) == 4.3 and round(p[2] / p[0]) == 336


def test_numbers_in_text():
    assert round(100 * 120 / 130) == 92 and round(100 * 152 / 164) == 93
    assert round(677 + 840 + 467 + 627 + 607 + 452) == 3670
    assert round(250000 / 7 / 20) == 1786 and round(250000 / 7 / 15) == 2381  # patients supplied by the week's make
    assert round(20 / 0.55) == 36
