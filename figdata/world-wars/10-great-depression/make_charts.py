"""GDP per person, bank suspensions, world trade and output."""
from cited import load_cited
from econdata import maddison
from figout import write_table


def gdp():
    d = maddison(["USA", "GBR", "DEU", "FRA", "JPN", "CHL"], 1925, 1935).pivot(index="year", columns="iso3", values="gdppc")
    return (100 * d / d.loc[1929]).reset_index()[["year", "USA", "GBR", "DEU", "FRA", "JPN", "CHL"]]


def suspensions():
    return load_cited(__file__, "suspensions").drop(columns="ledger")


def world():
    return load_cited(__file__, "world").drop(columns="ledger")


if __name__ == "__main__":
    write_table(gdp(), __file__, "gdp")
    write_table(suspensions(), __file__, "suspensions")
    write_table(world(), __file__, "world")
