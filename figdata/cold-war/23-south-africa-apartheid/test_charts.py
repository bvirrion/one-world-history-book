"""Numbers printed in chapter 23."""
from make_charts import deaths, gdp


def test_gdp():
    g = gdp().set_index("year").round(0)
    assert g.ZAF.loc[[1950, 1960, 1974, 1981, 1991]].astype(int).tolist() == [4041, 4847, 6853, 7141, 6035]
    assert g.ZAF.idxmax() == 1981
    assert g.loc[[1950, 1991], "BRA"].astype(int).tolist() == [2236, 7888]
    assert g.loc[[1950, 1991], "BWA"].astype(int).tolist() == [489, 5616]


def test_deaths():
    d = deaths()
    assert d.deaths.astype(int).sum() == 5707 and len(d) == 6
