from make_tables import authors


def test_authors():
    d = authors()
    assert (d.low <= d.high).all()
    assert len(d) == 7 and d.row.iloc[-1] == 1
    assert d.high.max() / d.low.min() > 20
