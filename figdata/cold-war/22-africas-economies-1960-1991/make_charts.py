"""GDP per person, deaths of small children and foreign debt, six African countries."""
from econdata import maddison, wdi
from figout import write_table

ISO = ["BWA", "CIV", "GHA", "KEN", "COD", "ZMB"]
CHILD = ["BWA", "GHA", "CIV", "ZMB"]
DEBT = ["CIV", "GHA", "ZMB", "COD", "BWA"]


def gdp():
    return maddison(ISO, 1960, 1991).pivot(index="year", columns="iso3", values="gdppc").reset_index()


def child():
    return wdi("SH.DYN.MORT", CHILD, since=1960, until=1991).pivot(index="year", columns="iso3", values="value").reset_index()


def debt():
    return wdi("DT.DOD.DECT.GN.ZS", DEBT, since=1970, until=1991).pivot(index="year", columns="iso3", values="value").reset_index()


def sub_saharan():
    """GDP per person of the countries south of the Sahara with figures for 1960, 1973 and 1991."""
    m = maddison(None, 1960, 1991)
    p = m[m.region.str.contains("Sub")].pivot(index="year", columns="iso3", values="gdppc").loc[[1960, 1973, 1991]]
    return p.dropna(axis=1)


if __name__ == "__main__":
    write_table(gdp().round(1), __file__, "gdp")
    write_table(child().round(1), __file__, "child")
    write_table(debt().round(1), __file__, "debt")
