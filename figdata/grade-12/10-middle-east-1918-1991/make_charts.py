"""Charts of chapter 38: people of Palestine by religion, 1922, 1931 and 1946; price of crude oil, 1972 to 1991."""
from cited import load_cited
from econdata import jst
from figout import write_table


def people():
    p = load_cited(__file__, "people")
    for c in ["muslims", "jews", "christians"]:
        p[c] = p[c].astype(float) / 1000
    p["year"] = p.year.str[1:].astype(int)
    p["pos"] = range(len(p))
    return p[["pos", "year", "muslims", "jews", "christians"]].round(1)


def prices():
    p = load_cited(__file__, "price")
    p["year"] = p.year.str[1:].astype(int)
    c = jst(["USA"], since=1972, until=1991, cols=["cpi"])[["year", "cpi"]]
    p = p.merge(c, on="year")
    p["real"] = p.nominal * float(c.set_index("year").cpi[1991]) / p.cpi
    return p[["year", "nominal", "real"]].round(2)


if __name__ == "__main__":
    write_table(people(), __file__, "people")
    write_table(prices(), __file__, "price")
