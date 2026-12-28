"""Income per person, prices, money, debt and Chile's yearly growth: Maddison Project Database and World Development Indicators."""
from econdata import maddison, wdi
from figout import write_table

SIX = ["ARG", "BRA", "CHL", "COL", "MEX", "VEN"]
PRICES = ["ARG", "BOL", "BRA", "PER"]
DEBT = ["ARG", "BRA", "COL", "MEX"]
MAP = "ARG BOL BRA CHL COL CRI CUB DOM ECU SLV GTM HND HTI JAM MEX NIC PAN PRY PER TTO URY VEN".split()


def series(code, isos, a, b):
    return wdi(code, isos, a, b).pivot(index="year", columns="iso3", values="value")


def gdp():
    return maddison(SIX, 1945, 1991).pivot(index="year", columns="iso3", values="gdppc")


def growth(iso, a, b):
    """Average yearly growth of GDP per person, per cent."""
    g = maddison([iso], a, b).set_index("year")["gdppc"]
    return 100 * ((g[b] / g[a]) ** (1 / (b - a)) - 1)


def decade():
    """Change of GDP per person between 1980 and 1990, per cent."""
    m = maddison(MAP, 1980, 1990).pivot(index="year", columns="iso3", values="gdppc")
    return 100 * (m.loc[1990] / m.loc[1980] - 1)


def prices():
    return series("NY.GDP.DEFL.KD.ZG", PRICES, 1980, 1991)


def money():
    return series("FM.LBL.BMNY.ZG", PRICES, 1980, 1991)


def debt():
    return series("DT.DOD.DECT.GN.ZS", DEBT, 1970, 1991)


def chile():
    return series("NY.GDP.MKTP.KD.ZG", ["CHL"], 1961, 1991)


if __name__ == "__main__":
    write_table(gdp().round(0).reset_index(), __file__, "gdp")
    write_table(prices().round(1).reset_index(), __file__, "prices")
    write_table(debt().round(1).reset_index(), __file__, "debt")
    write_table(chile().round(1).reset_index(), __file__, "chile")
