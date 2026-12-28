"""Price of crude, yearly average, in dollars of the day and in dollars of 1991 (consumer prices of the United States, JST); oil rents (WDI)."""
from cited import load_cited
from econdata import jst, wdi
from figout import write_table


def prices():
    p = load_cited(__file__, "price")
    p["year"] = p.year.str[1:].astype(int)
    c = jst(["USA"], since=1972, until=1991, cols=["cpi"])[["year", "cpi"]]
    p = p.merge(c, on="year")
    p["real"] = p.nominal * float(c.set_index("year").cpi[1991]) / p.cpi
    return p[["year", "nominal", "real"]].round(2)


if __name__ == "__main__":
    write_table(prices(), __file__, "price")
    r = wdi("NY.GDP.PETR.RT.ZS", ["SAU", "IRN", "VEN", "NGA"], since=1970, until=1991)
    write_table(r.pivot(index="year", columns="iso3", values="value").reset_index(), __file__, "rents")
