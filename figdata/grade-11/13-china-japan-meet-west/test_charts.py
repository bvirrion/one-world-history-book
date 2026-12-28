import make_charts as c


def test_income():
    j, k = c.income("JPN"), c.income("CHN")
    assert j.gdppc.iloc[-1] / k.gdppc.iloc[-1] > 2


def test_attend():
    d = c.attend()
    assert (d.boys > d.girls).all() and d.girls.is_monotonic_increasing
