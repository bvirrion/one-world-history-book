import make_charts as c


def test_totals():
    s = c.total("SUN").set_index("year")["index"]
    u = c.total("USA").set_index("year")["index"]
    assert abs(s[1970] - 160.3) < 0.3 and abs(s[1980] - 202.7) < 0.3
    assert abs(u[1970] - 150.6) < 0.3 and abs(u[1980] - 206.7) < 0.3


def test_official():
    o = c.official().set_index("year")["index"]
    assert 198 < o[1970] < 199 and 321 < o[1980] < 323


def test_productivity():
    d = c.load_cited(c.__file__, "productivity").set_index("year")
    assert d.loc[1989, "gdr"] == 50 and d.loc[1960, "gdr"] == 75
