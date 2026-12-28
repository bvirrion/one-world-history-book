import make_charts as c


def test_child():
    d = c.child().set_index("year")
    assert (d.loc[1913] < d.loc[1800] / 1.8).all()


def test_havana():
    d = c.havana()
    assert d.deaths.iloc[-1] == 18 and len(d) == 5
