import make_charts as c


def test_arrivals():
    d = c.arrivals()
    assert (d["usa"] < d["all"]).all() and d["all"].max() == 1415


def test_returns():
    assert c.returns().share.is_monotonic_decreasing
