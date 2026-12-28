import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import mitayos, newspain  # noqa: E402


def test_mitayos():
    d = mitayos()
    first, last = d.men.iloc[0], d.men.iloc[-1]
    assert round(100 * (1 - last / first)) == 77
    assert round(100 * (1 - d.men.iloc[1] / first)) == 71


def test_new_spain():
    d = newspain()
    assert round(d.million.sum(), 1) == 6.1
    assert round(100 * d.million.max() / d.million.sum()) == 41


def test_arithmetic_of_the_exercises():
    # gold: 557 t reached Lisbon, 78 and 22 per cent
    assert round(557 * 0.22) == 123
    # one man in seven: a turn every seven years; turns between 18 and 50
    assert (50 - 18) // 7 == 4
    # Potosí: one week of work in three
    assert round(52 / 3) == 17
