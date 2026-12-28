"""Numbers printed in chapter 17."""
from econdata import maddison, wdi


def test_gdp():
    m = maddison(["IRN", "IRQ", "TUR"], since=1950, until=1991).pivot(index="year", columns="iso3", values="gdppc").round(0)
    assert m.IRN[1953] == 2531 and m.IRN[1976] == 10665 and m.IRN[1988] == 5249
    assert m.IRQ[1979] == 10769 and m.IRQ[1988] == 4635 and m.IRQ[1991] == 1519
    assert m.TUR[1950] == 2079 and m.TUR[1991] == 8658


def test_society():
    u = wdi("SP.URB.TOTL.IN.ZS", ["IRN"], since=1960, until=1991).set_index("year").value
    s = wdi("SP.DYN.LE00.IN", ["IRN"], since=1960, until=1991).set_index("year").value
    lit = wdi("SE.ADT.LITR.ZS", ["IRN"], since=1960, until=1991).set_index("year").value
    assert round(u[1960]) == 34 and round(u[1978], 1) == 48.5 and round(s[1960]) == 43 and round(s[1978]) == 56
    assert round(lit[1976], 1) == 36.5 and round(lit[1986], 1) == 52.3
