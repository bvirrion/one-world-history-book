import make_charts as c


def test_slaves():
    d = c.slaves("us")
    assert d.millions.is_monotonic_increasing and 3.9 < d.millions.iloc[-1] < 4
    assert len(c.slaves("cuba")) == 4


def test_voters():
    d = c.voters()
    assert d.after.iloc[0] / d.before.iloc[0] < 0.1
