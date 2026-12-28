import make_charts as c


def test_density():
    d = c.density()
    assert abs(d.km.iloc[0] - 0.19) < 0.01 and abs(d.km.iloc[-1] - 67.75) < 0.01
    assert d.km.is_monotonic_increasing


def test_days():
    d = c.days()
    assert (d.after < d.before / 2 + 1).all()
