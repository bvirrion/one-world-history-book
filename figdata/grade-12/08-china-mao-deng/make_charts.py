"""Charts of chapter 36: births and deaths per 1000 people 1957-1991 (registers, then World Bank), output per person of four countries."""
import pandas as pd
from cited import load_cited
from econdata import maddison, wdi
from figout import write_table


def rates():
    r = load_cited(__file__, "rates").drop(columns="ledger")
    r = r.apply(pd.to_numeric, errors="coerce")
    out = {}
    for col, code in (("deaths", "SP.DYN.CDRT.IN"), ("births", "SP.DYN.CBRT.IN")):
        w = wdi(code, ["CHN"], since=1967, until=1991)[["year", "value"]].rename(columns={"value": col})
        out[col] = pd.concat([r[["year", col]].dropna(), w.dropna()], ignore_index=True).sort_values("year")
    return out


def output():
    d = maddison(["CHN", "IND", "KOR", "TWN"], since=1950, until=1991)
    return d.pivot(index="year", columns="iso3", values="gdppc").reset_index()


if __name__ == "__main__":
    o = rates()
    write_table(o["deaths"], __file__, "deaths")
    write_table(o["births"], __file__, "births")
    write_table(output(), __file__, "output")
