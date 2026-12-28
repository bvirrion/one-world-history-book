"""Chart of chapter 22: shares of saltpetre, sulphur and charcoal in the powders of 1044 (weights) and of England (per cent)."""
import pandas as pd
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    a = load_cited(__file__, "powder").drop(columns="ledger")
    b = load_cited(__file__, "england").drop(columns=["ledger", "year"])
    t = pd.concat([a, b], ignore_index=True).astype(float)
    t = (100 * t.div(t.sum(axis=1), axis=0)).round(1)
    t.insert(0, "row", range(len(t)))
    write_table(t, __file__, "powder")
