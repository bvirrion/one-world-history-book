"""Charts of chapter 7: life expectancy (WDI) and published ranges of deaths in campaigns (ledger)."""
import pandas as pd
from cited import load_cited
from econdata import wdi
from figout import write_table

if __name__ == "__main__":
    t = load_cited(__file__, "tolls").drop(columns="ledger").apply(pd.to_numeric, errors="coerce")
    t["span"] = t["high"] - t["low"]
    t["sspan"] = t["shigh"] - t["slow"]
    write_table(t, __file__, "tolls")
    write_table(t[t["slow"].notna()], __file__, "studies")
    d = wdi("SP.DYN.LE00.IN", ["CHN", "IND", "IDN"], since=1960, until=1978)
    write_table(d.pivot(index="year", columns="iso3", values="value").reset_index(), __file__, "life")
