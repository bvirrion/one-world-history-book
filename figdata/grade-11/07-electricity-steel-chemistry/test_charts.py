import make_charts as c


def test_shares():
    d = c.shares()
    assert abs(d.gbs.iloc[0] - 32.7) < 0.1 and abs(d.uss.iloc[-1] - 46.4) < 0.1
    assert (abs(d[["uss", "des", "gbs", "rest"]].sum(axis=1) - 100) < 0.2).all()


def test_aluminium():
    assert c.aluminium().shillings.is_monotonic_decreasing
