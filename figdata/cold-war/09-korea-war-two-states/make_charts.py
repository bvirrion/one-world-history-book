"""Charts of chapter 9: published ranges of the war's deaths, and bomb damage of six northern cities (ledger)."""
import pandas as pd
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    t = load_cited(__file__, "tolls").drop(columns="ledger").apply(pd.to_numeric)
    t["span"] = (t["high"] - t["low"]).clip(lower=20)  # a single figure is drawn as a thin bar
    write_table(t, __file__, "tolls")
    c = load_cited(__file__, "cities").drop(columns="ledger").apply(pd.to_numeric)
    write_table(c, __file__, "cities")
