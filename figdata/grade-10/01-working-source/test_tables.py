from make_tables import army


def test_army():
    d = army()
    assert len(d) == 8
    assert d.thousand.is_monotonic_decreasing
    assert d.thousand.iloc[0] == 400 and d.thousand.iloc[-1] == 60
