"""GDP per person of three countries, and the Commission's table of deaths in political violence."""
from cited import load_cited
from econdata import maddison
from figout import write_table


def gdp():
    return maddison(["ZAF", "BWA", "BRA"], 1950, 1991).pivot(index="year", columns="iso3", values="gdppc").reset_index()


def deaths():
    return load_cited(__file__, "deaths").drop(columns="ledger")


if __name__ == "__main__":
    write_table(gdp().round(1), __file__, "gdp")
    write_table(deaths(), __file__, "deaths")
