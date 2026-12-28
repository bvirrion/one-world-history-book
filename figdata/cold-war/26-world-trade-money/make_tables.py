"""World exports in constant prices, exchange rates against the dollar, London's registered dock workers."""
import pandas as pd
from cited import load_cited
from econdata import jst, pwt, wdi
from figout import write_table


def exports():
    w = wdi("TX.VAL.MRCH.CD.WT", ["WLD"], 1960, 1991)[["year", "value"]]
    cpi = jst(["USA"], 1960, 1991, ["cpi"])[["year", "cpi"]]
    d = w.merge(cpi, on="year").sort_values("year")
    d["current_bn"] = d.value / 1e9
    real = d.value / d.cpi
    d["real_index"] = 100 * real / real.iloc[0]
    return d[["year", "current_bn", "real_index"]]


def rates():
    """Value of one unit of each currency in dollars, 1960 = 100 (PWT, yearly averages of the market rate)."""
    p = pwt(["DEU", "JPN", "GBR"], 1950, 1991).pivot(index="year", columns="iso3", values="xr")
    v = 100 * p.loc[1960] / p
    return v.rename(columns={"DEU": "mark", "JPN": "yen", "GBR": "pound"}).reset_index()[["year", "mark", "yen", "pound"]]


def dockers():
    d = load_cited(__file__, "london_dockers").drop(columns="ledger")
    return d.astype({"year": int, "workers": float})


if __name__ == "__main__":
    write_table(exports(), __file__, "exports")
    write_table(rates(), __file__, "rates")
    write_table(dockers(), __file__, "dockers")
