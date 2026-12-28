"""Numbers printed in chapter 42."""
from make_charts import gdp, index, table


def test_index():
    assert [round(index(c, 1985, 1990)) for c in ("official", "income", "market")] == [112, 155, 143]
    assert round(100 * index("income", 1985, 1989) / index("market", 1985, 1989)) == 119


def test_oil():
    p = table("oil").set_index("year").price
    assert round(100 * (p[1986] / p[1985] - 1)) == -52


def test_stock():
    s = table("stock").set_index("year").days
    assert s.max() == s[1985] == 118 and s[1989] == 80


def test_gdp():
    assert gdp().loc[[1985, 1989, 1990, 1991]].tolist() == [10692, 11336, 10989, 10388]
