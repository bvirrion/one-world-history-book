"""China 1950-1991: income per person, grain per hectare, growth and prices: Maddison Project Database and World Development Indicators."""
from econdata import maddison, wdi
from figout import write_table


def series(code, isos, a, b):
    return wdi(code, isos, a, b).pivot(index="year", columns="iso3", values="value")


def gdp():
    return maddison(["CHN", "IND"], 1950, 1991).pivot(index="year", columns="iso3", values="gdppc")


def cereal():
    return series("AG.YLD.CREL.KG", ["CHN", "IND"], 1961, 1991) / 1000


def tempo():
    """Growth of output and rise of the GDP deflator, per cent a year."""
    g = series("NY.GDP.MKTP.KD.ZG", ["CHN"], 1978, 1991)["CHN"].rename("growth")
    p = series("NY.GDP.DEFL.KD.ZG", ["CHN"], 1978, 1991)["CHN"].rename("prices")
    return g.to_frame().join(p)


def rate(iso, a, b):
    """Average yearly growth of GDP per person, per cent."""
    g = maddison([iso], a, b).set_index("year")["gdppc"]
    return 100 * ((g[b] / g[a]) ** (1 / (b - a)) - 1)


if __name__ == "__main__":
    write_table(gdp().round(0).reset_index(), __file__, "gdp")
    write_table(cereal().round(2).reset_index(), __file__, "cereal")
    write_table(tempo().round(1).reset_index(), __file__, "tempo")
