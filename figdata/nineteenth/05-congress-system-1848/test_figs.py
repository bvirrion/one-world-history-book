import make_charts as c


def test_income():
    d = c.income().set_index("year")
    assert (d.loc[1845] == 100).all()
    assert d.loc[1847, "DEU"] < 97 and d.loc[1848, "FRA"] < d.loc[1847, "FRA"]


def test_hungary():
    assert c.hungary().millions.sum() == 14
