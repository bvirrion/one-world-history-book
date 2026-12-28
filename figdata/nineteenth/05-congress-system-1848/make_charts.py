"""Chapter 5 of Book 6: income per head 1840-1852 (index, 1845 = 100); the peoples of Hungary about 1848."""
from cited import load_cited
from econdata import maddison
from figout import write_table


def income():
    d = maddison(["FRA", "DEU", "GBR"], since=1840)
    d = d[d.year <= 1852].pivot(index="year", columns="iso3", values="gdppc")
    return (100 * d / d.loc[1845]).round(1).reset_index()


def hungary():
    d = load_cited(__file__, "hungary")
    d["row"] = range(1, len(d) + 1)
    return d[["row", "millions"]]


if __name__ == "__main__":
    write_table(income(), __file__, "income")
    write_table(hungary(), __file__, "hungary")
