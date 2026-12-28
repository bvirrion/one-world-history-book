"""Numbers printed in chapter 25."""
from make_charts import chile, debt, decade, gdp, growth, money, prices
from make_maps import colour


def test_growth():
    assert [round(growth(c, 1950, 1973), 1) for c in ("BRA", "MEX", "VEN", "COL", "ARG", "CHL", "USA", "ESP")] == [4.4, 3.4, 2.7, 2.1, 2.1, 1.3, 2.5, 5.4]
    assert round(growth("CHL", 1973, 1989), 1) == 1.5


def test_levels():
    g = gdp()
    assert g.loc[1945, "ARG"] / g.loc[1945, "BRA"] > 3.8
    assert g.loc[1990, "ARG"] < g.loc[1973, "ARG"]


def test_decade():
    d = decade().round(0).astype(int)
    assert [d[c] for c in ("ARG", "BOL", "PER", "VEN", "MEX", "BRA", "CHL", "COL")] == [-22, -15, -29, -19, -2, -5, 13, 13]
    c = [colour(x) for x in decade()]
    assert (c.count("mapA"), c.count("mapE"), c.count("mapC")) == (9, 6, 7)


def test_prices_money():
    p, m = prices().round(0).astype(int), money().round(0).astype(int)
    assert p.loc[1985, "BOL"] == 12339 and m.loc[1985, "BOL"] == 6988
    assert p.loc[[1984, 1986, 1987], "BOL"].tolist() == [1443, 230, 15]
    assert m.loc[[1984, 1986, 1987], "BOL"].tolist() == [1429, 184, 95]
    assert p.loc[1989, "ARG"] == 3046 and m.loc[1989, "ARG"] == 2235
    assert p.loc[1990, "PER"] == 6261 and m.loc[1990, "PER"] == 6385


def test_debt_chile():
    d, c = debt().round(0), chile()["CHL"].round(1)
    assert d.loc[[1975, 1981, 1982, 1987, 1991], "MEX"].astype(int).tolist() == [21, 31, 50, 78, 38]
    assert c.loc[[1971, 1972, 1973, 1975, 1977, 1982, 1983, 1989]].tolist() == [9.6, -0.7, -5.0, -12.3, 11.1, -11.5, -4.9, 10.4]
