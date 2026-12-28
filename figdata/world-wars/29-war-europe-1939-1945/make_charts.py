"""Chapter 29: armed forces (Harrison 1998, table 1-5), combat aircraft (table 1-6), war dead by country (cited)."""
import pandas as pd
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    f = load_cited(__file__, "forces").drop(columns="ledger").set_index("country").T
    f = f.apply(pd.to_numeric, errors="coerce").div(1000).astype(object)
    f = f.where(f.notna(), "nan")
    f.insert(0, "year", [int(c[1:]) for c in f.index])
    write_table(f.reset_index(drop=True), __file__, "forces")
    write_table(load_cited(__file__, "aircraft").drop(columns="ledger"), __file__, "aircraft")
    d = load_cited(__file__, "dead").drop(columns="ledger")
    assert abs(float(d.military[0]) + float(d.civilian[0]) - 26.6) < 1e-6
    d = d.replace("", "0")
    d["row"] = range(len(d), 0, -1)
    write_table(d, __file__, "dead")
