import make_charts as c


def test_cloth():
    d = c.cloth()
    assert d.share.is_monotonic_increasing and 36 < d.share.iloc[-1] < 37.5


def test_home():
    assert abs(c.home().amount.sum() - 17.7) < 0.05
