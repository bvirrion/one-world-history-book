"""Numbers printed in chapter 19."""
from econdata import maddison, wdi

ISOS = ["IDN", "MYS", "PHL", "MMR", "THA", "SGP"]


def table(code, isos=ISOS):
    return wdi(code, isos, since=1960, until=1991).pivot(index="year", columns="iso3", values="value")


def test_gdppc():
    d = maddison(ISOS, since=1960, until=1990).pivot(index="year", columns="iso3", values="gdppc").round(0)
    assert list(d.loc[1965, ["IDN", "MMR", "MYS", "PHL", "SGP", "THA"]]) == [1567, 983, 2876, 2603, 3991, 2085]
    assert list(d.loc[1990, ["IDN", "MMR", "MYS", "PHL", "SGP", "THA"]]) == [4007, 1253, 8179, 3502, 22666, 7385]


def test_prices():
    p = table("FP.CPI.TOTL.ZG")
    assert round(p.loc[1966, "IDN"]) == 1136 and round(p.loc[1965, "IDN"]) == 307 and round(p.loc[1970, "IDN"]) == 12
    assert round(p.loc[1984, "PHL"]) == 50


def test_children():
    m = table("SH.DYN.MORT").round(0)
    assert list(m.loc[1970, ["IDN", "MMR", "MYS", "PHL", "SGP", "THA"]]) == [166, 173, 56, 83, 27, 100]
    assert list(m.loc[1990, ["IDN", "MMR", "MYS", "PHL", "SGP", "THA"]]) == [83, 115, 17, 56, 8, 37]


def test_manufacturing():
    m = table("NV.IND.MANF.ZS").round(0)
    assert m.loc[1960, "MYS"] == 10 and m.loc[1990, "MYS"] == 24 and m.loc[1960, "THA"] == 13 and m.loc[1990, "THA"] == 27
