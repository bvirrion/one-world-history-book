"""Immigrants to the United States by year, and output per person in six American countries."""
from cited import load_cited
from econdata import maddison
from figout import write_table

ISO = ["USA", "ARG", "CHL", "CUB", "MEX", "BRA"]


def immigrants():
    d = load_cited(__file__, "immigrants")[["year", "immigrants"]].astype(int)
    d["thousands"] = (d.immigrants / 1000).round(1)
    return d[["year", "thousands"]]


def income():
    m = maddison()
    d = m[m.iso3.isin(ISO) & m.year.between(1919, 1941)]
    d = d.pivot(index="year", columns="iso3", values="gdppc")[ISO] / 1000
    return d.round(3).reset_index()


if __name__ == "__main__":
    write_table(immigrants(), __file__, "immigrants")
    write_table(income(), __file__, "income")
