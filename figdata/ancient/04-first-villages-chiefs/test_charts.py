import make_charts as c


def test_wilson():
    a, b = c.wilson(0.5, 100)
    assert abs(a - 0.4038) < 1e-3 and abs(b - 0.5962) < 1e-3


def test_trauma():
    d = c.trauma()
    assert d.n.sum() == 2363 and (d.minus > 0).all() and (d.plus > 0).all()
