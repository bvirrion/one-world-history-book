from make_tables import people


def test_ranges():
    d = people()
    assert (d.low <= d.high).all()
    assert list(d.place)[:2] == ["China", "Central Mexico"]
    assert d.row.iloc[-1] == 1
    c = d[d.place == "Central Mexico"].iloc[0]
    assert 5 < c.high / c.low < 6
