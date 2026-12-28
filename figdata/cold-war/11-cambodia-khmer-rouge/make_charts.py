"""Charts of chapter 11: published estimates of the dead of 1975-1979 and the prisoners of S-21 by group (ledger)."""
import pandas as pd
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "estimates").drop(columns="ledger").apply(pd.to_numeric)
    d["low"], d["high"] = d["low"] / 1000, d["high"] / 1000
    d["best"] = d["best"] / 1000
    middle = d["pos"] == 4  # Sliwinski gives a narrow range and no central figure: dot in its middle
    d.loc[middle, "best"] = (d["low"] + d["high"])[middle] / 2
    # the dot is the author's figure (for Heuveline his median, 1.90), not the middle of the range
    d["minus"], d["plus"] = d["best"] - d["low"], d["high"] - d["best"]
    write_table(d, __file__, "estimates")
    s = load_cited(__file__, "s21").drop(columns="ledger").apply(pd.to_numeric)
    write_table(s, __file__, "s21")
