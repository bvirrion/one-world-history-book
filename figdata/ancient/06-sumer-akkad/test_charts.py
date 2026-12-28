import make_charts as c


def test_hire():
    d = c.hire()
    assert len(d) == 6 and d.gur.astype(float).sum() == 35


def test_euphrates():
    d = c.euphrates()
    assert len(d) == 7 and d.flow.astype(float).is_monotonic_increasing
