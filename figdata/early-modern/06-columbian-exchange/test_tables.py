import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import americas, calories  # noqa: E402


def test_ranges():
    d = americas()
    assert len(d) == 6
    assert (d.low <= d.high).all()
    assert d.high.max() / d.low.min() == 14


def test_calories():
    d = calories()
    assert len(d) == 7 and d.mcal.max() == 9.9 and d.mcal.min() == 4.2
    assert len(calories("new")) == 3 and len(calories("old")) == 4


def test_epidemic_arithmetic_of_the_exercise():
    n = 1000.0
    for i in range(3):
        n *= 0.7
        if i < 2:
            n *= 1.005 ** 25
    assert round(n) == 440
    n = 1000.0
    for i in range(3):
        n *= 0.7
        if i < 2:
            n *= 0.995 ** 25
    assert round(n) == 267
