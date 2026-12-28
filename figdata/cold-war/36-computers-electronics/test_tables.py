import math

from make_tables import chips, work


def test_chips_grow_between_doubling_each_year_and_each_two_years():
    m, p = chips("memory"), chips("processor")
    a = math.log2(m.parts.iloc[-1] / m.parts.iloc[0]) / (m.year.iloc[-1] - m.year.iloc[0])
    b = math.log2(p.parts.iloc[-1] / p.parts.iloc[0]) / (p.year.iloc[-1] - p.year.iloc[0])
    assert 0.6 < a < 0.7 and 0.45 < b < 0.5     # doublings a year


def test_work():
    w = work().set_index("group")
    assert w.loc["office", "women"] > w.loc["office", "men"] and w.men.is_monotonic_decreasing
