"""Numbers printed in chapter 16."""
from econdata import wdi
from make_charts import prices


def test_price():
    p = prices().set_index("year").nominal
    assert p[1980] == p.max() and 5.3 < p[1974] / p[1972] < 5.6


def test_real():
    r = prices().set_index("year").real
    assert r[1986] < r[1974] < r[1980]


def test_rents():
    r = wdi("NY.GDP.PETR.RT.ZS", ["SAU"], since=1970, until=1991).set_index("year").value
    assert round(r[1970]) == 25 and round(r[1979]) == 87 and round(r[1986]) < 25
