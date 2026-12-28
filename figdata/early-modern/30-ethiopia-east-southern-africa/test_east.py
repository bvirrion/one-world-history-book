import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import cape  # noqa: E402


def test_totals_of_the_rolls():
    d = cape().set_index("year")
    assert 254 + 88 + 231 == d.loc[1687, "free"]
    assert 230 + 44 + 36 == d.loc[1687, "slaves"]
    assert 3613 + 2460 + 6955 == d.loc[1791, "free"]
    assert 11026 + 3687 + 2683 == d.loc[1791, "slaves"]
    # more slaves than colonists in every later roll
    assert (d.loc[1754:, "slaves"] > d.loc[1754:, "free"]).all()
    # men and women among adult slaves, 1791: about three to one
    assert round(11026 / 3687) == 3


def test_smallpox():
    # rolls of 1712 and 1716
    assert round(100 * (1 - 1697 / 1939)) == 12


def test_khoikhoi_after_twenty_per_cent():
    # 50,000 in 1652; 5,000 after a loss of nine tenths; 2.4 per cent a year to reach 20,000 in 1780
    assert 50000 * 0.1 == 5000
    assert 1.02 < (20000 / 5000) ** (1 / 57) < 1.03


def test_dates_1660():
    assert (date(1660, 5, 5) - date(1660, 4, 6)).days == 29
