import make_charts as c


def test_worldpop():
    d = c.worldpop()
    assert len(d) == 8 and d.low.min() == 1 and d.high.max() == 50 and (d.high >= d.low).all()
