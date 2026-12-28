"""Numbers printed in chapter 18."""
from econdata import maddison


def test_gdppc():
    d = maddison(["IDN", "MYS", "PHL", "MMR"], since=1938, until=1970).pivot(index="year", columns="iso3", values="gdppc").round(0)
    assert list(d.loc[1950, ["IDN", "MMR", "MYS", "PHL"]]) == [1280, 631, 2485, 1706]
    assert list(d.loc[1938, ["IDN", "MMR", "MYS", "PHL"]]) == [1655, 1180, 2515, 2295]
    assert list(d.loc[1960, ["IDN", "MMR", "MYS", "PHL"]]) == [1613, 899, 2439, 2353]
