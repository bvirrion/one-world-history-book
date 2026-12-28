"""Charts of chapter 12: prisoners of the Gulag in four years, and where they worked in 1950 (ledger, after Gregory 2003)."""
import pandas as pd
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    g = load_cited(__file__, "gulag").drop(columns="ledger").apply(pd.to_numeric)
    g["colonies"] = (g["total"] - g["camps"]).round(1)
    write_table(g, __file__, "gulag")
    s = load_cited(__file__, "sectors").drop(columns="ledger").apply(pd.to_numeric)
    write_table(s, __file__, "sectors")
