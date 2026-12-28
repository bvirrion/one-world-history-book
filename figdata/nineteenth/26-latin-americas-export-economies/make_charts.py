"""Chapter 26 of Book 6: income per head in four countries 1870-1913; the price of coffee as an official of Sao Paulo drew it in 1907."""
from cited import load_cited
from econdata import maddison
from figout import write_table

COUNTRIES = {"ARG": "argentina", "CHL": "chile", "BRA": "brazil", "PER": "peru"}


def income():
    d = maddison(list(COUNTRIES), 1870, 1913)
    out = d.pivot(index="year", columns="iso3", values="gdppc").rename(columns=COUNTRIES)
    return out.interpolate().round(0).reset_index()  # Argentina has no figure for 1871-1874: joined by a straight line


def coffee():
    d = load_cited(__file__, "coffee")
    d["row"] = range(1, len(d) + 1)
    return d[["row", "period", "price"]]


if __name__ == "__main__":
    write_table(income(), __file__, "income")
    write_table(coffee(), __file__, "coffee")
