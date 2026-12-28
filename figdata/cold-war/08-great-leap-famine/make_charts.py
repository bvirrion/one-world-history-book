"""Charts of chapter 8: registered birth and death rates, and published estimates of the famine's deaths (ledger)."""
import pandas as pd
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    r = load_cited(__file__, "rates").drop(columns="ledger").apply(pd.to_numeric, errors="coerce")
    write_table(r[["year", "deaths"]], __file__, "deaths")
    write_table(r[["year", "births"]].dropna(), __file__, "births")
    e = load_cited(__file__, "estimates").drop(columns="ledger").apply(pd.to_numeric, errors="coerce")
    e["span"] = (e["high"] - e["low"]).clip(lower=0.6)  # a single figure is drawn as a thin bar
    write_table(e, __file__, "estimates")
