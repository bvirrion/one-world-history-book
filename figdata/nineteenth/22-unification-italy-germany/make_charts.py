"""Chapter 22 of Book 6: income per head of Italy, Germany and France 1850-1913; public debt of Italy and Germany, 1870-1913."""
from econdata import jst, maddison
from figout import write_table

COUNTRIES = {"ITA": "italy", "DEU": "germany", "FRA": "france"}


def income():
    d = maddison(list(COUNTRIES), 1850, 1913)
    return d.pivot(index="year", columns="iso3", values="gdppc").rename(columns=COUNTRIES).round(0).reset_index()


def debt():
    d = jst(["ITA", "DEU"], 1870, 1913).pivot(index="year", columns="iso3", values="debtgdp")
    return (100 * d).round(1).rename(columns=COUNTRIES).reset_index()


if __name__ == "__main__":
    write_table(income(), __file__, "income")
    write_table(debt()[["year", "italy"]].dropna(), __file__, "debt-italy")
    write_table(debt()[["year", "germany"]].dropna(), __file__, "debt-germany")
