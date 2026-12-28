import make_charts as c


def test_lagos():
    d = c.lagos().set_index("year")
    assert len(d) == 43 and d.kernels.idxmax() == 1902 and d.oil.idxmax() == 1902
    e = d.loc[1866:].dropna()
    assert (e.kernels > e.oil).all()
    assert d.oil.isna().sum() == 1


def test_labour():
    d = c.labour()
    assert d.share.is_monotonic_decreasing and d.share.max() == 142
