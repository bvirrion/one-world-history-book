"""Chapter 31: military burden (Harrison 1998, table 1-8), Soviet output (table 7-7), consumption a head (Hancock and Gowing, p. 500), public debt (JST)."""
import pandas as pd
from cited import load_cited
from econdata import jst
from figout import write_table

if __name__ == "__main__":
    b = load_cited(__file__, "burden").drop(columns="ledger").set_index("country").T
    b = b.apply(pd.to_numeric, errors="coerce").astype(object)
    b = b.where(b.notna(), "nan")
    b.insert(0, "year", [int(c[1:]) for c in b.index])
    write_table(b.reset_index(drop=True), __file__, "burden")
    write_table(load_cited(__file__, "soviet").drop(columns="ledger"), __file__, "soviet")
    c = load_cited(__file__, "consume").drop(columns="ledger")
    c["row"] = range(len(c), 0, -1)
    write_table(c, __file__, "consume")
    d = jst(isos=["GBR", "USA", "DEU", "JPN"], since=1937, until=1946)
    d = d.pivot(index="year", columns="iso3", values="debtgdp") * 100
    assert abs(d.loc[1946, "GBR"] - 270) < 1 and abs(d.loc[1943, "DEU"] - 174) < 1
    d = d.round(1).astype(object)
    d.loc[1946, "JPN"] = float("nan")      # after the price rise of 1945 the share says nothing
    d = d.where(d.notna(), "nan")
    write_table(d.reset_index(), __file__, "debt")
