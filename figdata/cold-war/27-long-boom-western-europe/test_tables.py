from make_tables import catchup, lines


def test_known_values():
    d = lines().set_index("year")
    assert abs(d.germany[1950] - 6186) < 2 and abs(d.germany[1973] - 19074) < 2
    assert d.germany[1946] < 0.5 * d.germany[1938]


def test_catch_up():
    c = catchup().set_index("iso")
    assert len(c) == 17
    assert c.start.corr(c.growth) < -0.7
    assert abs(c.growth["GBR"] - 2.42) < 0.02 and abs(c.growth["DEU"] - 5.02) < 0.02
