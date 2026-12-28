"""Charts of chapter 10: American dead by year (National Archives) and published ranges of the Vietnamese dead (ledger)."""
import pandas as pd
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    u = load_cited(__file__, "usdead").drop(columns="ledger").apply(pd.to_numeric)
    write_table(u, __file__, "usdead")
    d = load_cited(__file__, "dead").drop(columns="ledger").apply(pd.to_numeric)
    d["span"] = d["high"] - d["low"]
    write_table(d, __file__, "dead")
