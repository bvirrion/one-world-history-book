from make_tables import china, prices, seville


def test_china():
    c = china()
    assert (c.total == c.japan + c.america).all()
    assert (c.japan > c.america).sum() == 4


def test_prices_before_silver():
    p, s = prices(), seville()
    assert len(p) == 30 and s.year.min() == 1553
    early = p[p.year == 1548].spain.iloc[0]
    assert 1.5 < early / 100 < 1.8
    peak = s.loc[s.seville.idxmax()]
    assert peak.year == 1593 and peak.seville == 274
