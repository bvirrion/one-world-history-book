"""Numbers printed in chapter 41."""
from econdata import wdi
from make_charts import cereal, gdp, rate, tempo


def test_growth():
    assert [round(rate(*x), 1) for x in (("CHN", 1950, 1978), ("CHN", 1978, 1991), ("IND", 1978, 1991), ("KOR", 1978, 1991), ("TWN", 1978, 1991))] == [2.8, 4.4, 2.3, 7.5, 6.4]
    g = gdp().round(0)
    assert g.loc[1978].tolist() == [1744, 1540] and g.loc[1991].tolist() == [3051, 2062]


def test_cereal():
    c = cereal()["CHN"].round(2)
    assert c.loc[[1965, 1978, 1984, 1991]].tolist() == [1.75, 2.79, 3.95, 4.23]


def test_tempo():
    t = tempo().round(1)
    assert t.growth.loc[[1984, 1988, 1989, 1990, 1991]].tolist() == [15.2, 11.2, 4.2, 3.9, 9.4]
    assert t.prices.loc[[1985, 1988]].tolist() == [10.2, 12.1]


def test_poverty():
    d = wdi("SI.POV.DDAY", ["CHN"], 1981, 1990).set_index("year")["value"].round(0)
    assert d[[1981, 1987, 1990]].tolist() == [97, 81, 83]
