"""Income per person in six countries, 1500-1800 (Broadberry, Guan and Li 2017, table 8), and efficiency growth (Clark 2012)."""
from cited import load_cited
from figout import write_table

COUNTRIES = ["britain", "netherlands", "italy", "japan", "china", "india"]


def income(country):
    t = load_cited(__file__, "income")[["year", country]]
    return t[t[country].astype(str) != ""].astype(int)


def efficiency():
    t = load_cited(__file__, "efficiency").drop(columns="ledger")
    t["y"] = [4, 3, 2, 1]
    return t


if __name__ == "__main__":
    for c in COUNTRIES:
        write_table(income(c), __file__, c)
    write_table(efficiency()[["y", "growth"]], __file__, "efficiency")
