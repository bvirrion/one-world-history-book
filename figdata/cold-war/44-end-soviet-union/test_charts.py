"""Numbers printed in chapter 44."""
from make_charts import GDP, SOVIET, UKRAINE, ranked, table


def test_votes():
    assert list(ranked("votes", "place", SOVIET).yes) == sorted(table("votes").yes, reverse=True)
    assert list(ranked("ukraine", "place", UKRAINE).yes) == sorted(table("ukraine").yes, reverse=True)


def test_gdp():
    g = table("gdp").set_index("state")
    assert list(ranked("gdp", "state", GDP).y1991) == sorted(g.y1991, reverse=True)
    r = lambda s, y: round(100 * g.loc[s, y] / g.loc["United States", y])
    assert (r("Soviet Union", "y1950"), r("Soviet Union", "y1991")) == (30, 28)
    assert (r("Japan", "y1950"), r("Japan", "y1991")) == (20, 85)
    assert round(g.loc["Soviet Union", "y1991"] / g.loc["Soviet Union", "y1950"], 1) == 2.3


def test_census():
    c = table("census").set_index("republic")
    s = (100 * c.russians / c.people).round().astype(int)
    assert dict(s) == {"ukraine": 22, "kazakhstan": 38, "latvia": 34, "estonia": 30}
    assert round((145155489 - 119865946) / 1e6, 1) == 25.3
    assert round(100 * 11355582 / (145155489 - 119865946)) == 45
