import make_charts as c


def test_assignat():
    d = c.assignat()
    assert len(d) == 57 and d.value.iloc[0] == 91.5 and d.value.iloc[-1] == 2.5
    assert d.t.is_monotonic_increasing
    low = d[(d.t > 1793) & (d.t < 1794)].value.min()
    assert low == 30


def test_bread():
    d = c.bread()
    assert len(d) == 7 and d.share.max() == 93.77 and d.share.iloc[-1] == 93.77
