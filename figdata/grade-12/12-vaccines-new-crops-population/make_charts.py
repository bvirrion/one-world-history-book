"""Charts of chapter 40: births and deaths in Mexico, the world's grain harvest and people, children per woman."""
from econdata import wdi
from figout import write_table


def births():
    b = wdi("SP.DYN.CBRT.IN", ["MEX"], since=1960, until=1991).set_index("year").value
    d = wdi("SP.DYN.CDRT.IN", ["MEX"], since=1960, until=1991).set_index("year").value
    return b.to_frame("births").join(d.to_frame("deaths")).reset_index()


def grain():
    s = {}
    for k, c in (("harvest", "AG.PRD.CREL.MT"), ("land", "AG.LND.CREL.HA"), ("people", "SP.POP.TOTL")):
        x = wdi(c, ["WLD"], since=1961, until=1991).set_index("year").value
        s[k] = 100 * x / x.loc[1961]
    d = s["harvest"].to_frame("harvest")
    d["people"], d["land"] = s["people"], s["land"]
    return d.reset_index()


def children():
    d = wdi("SP.DYN.TFRT.IN", ["KEN", "BGD", "MEX", "THA", "JPN"], since=1960, until=1991)
    return d.pivot(index="year", columns="iso3", values="value").reset_index()


if __name__ == "__main__":
    write_table(births(), __file__, "mexico")
    write_table(grain(), __file__, "grain")
    write_table(children(), __file__, "children")
