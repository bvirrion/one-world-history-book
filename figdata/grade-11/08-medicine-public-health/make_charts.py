"""Chapter 22 of Book 2: children dead before the age of five in three countries; yellow fever deaths in Havana."""
from cited import load_cited
from econdata import gapminder
from figout import write_table

VAR = "child_mortality_0_5_year_olds_dying_per_1000_born"


def child():
    d = gapminder(VAR, isos=["SWE", "FRA", "GBR"], since=1800, until=1913)
    p = d.pivot(index="year", columns="iso3", values="value").div(10).round(1).reset_index()
    return p[["year", "SWE", "FRA", "GBR"]]


def havana():
    d = load_cited(__file__, "havana")
    d["n"] = range(1, len(d) + 1)
    return d[["n", "deaths"]]


if __name__ == "__main__":
    write_table(child(), __file__, "child")
    write_table(havana(), __file__, "havana")
