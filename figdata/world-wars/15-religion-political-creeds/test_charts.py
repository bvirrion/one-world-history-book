import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import age, churches  # noqa: E402


def test_census():
    b, n, r, tot = 55277049, 42243214, 890869, 98411132
    assert b + n + r == tot
    assert round(100 * b / (b + n), 1) == 56.7 and round(100 * b / tot, 1) == 56.2
    assert round(100 * 41621572 / b) == 75 and round(100 * 8256550 / b) == 15
    assert list(age().share.round()) == [35, 44, 52, 64, 78, 88, 93]


def test_churches():
    c = churches().churches * 1000
    assert round(100 * (1 - c[1] / c[0])) == 64 and round(100 * (1 - c[2] / c[0])) == 91 and round(100 * (1 - c[3] / c[0]), 1) == 97.6
    assert round((c[1] - c[2]) / 2) == 5236  # closed a year, 1936-38
    assert round((c[0] - c[1]) / 19) == 1339
    assert round(100 * 6376 / 66140, 1) == 9.6
