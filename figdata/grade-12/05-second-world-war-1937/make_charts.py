"""Weapons built 1939-1945 and war dead by country (rows of Book 7)."""
import pandas as pd
from cited import load_cited
from figout import write_table


def arms():
    a, t = load_cited(__file__, "arms"), load_cited(__file__, "tanks")
    d = a[["country", "aircraft"]].merge(t[["country", "tanks"]], on="country")
    d["pos"] = range(1, len(d) + 1)
    return d


def dead():
    d = load_cited(__file__, "dead").drop(columns=["ledger"])
    for c in ("military", "civilian", "low", "high"):
        d[c] = pd.to_numeric(d[c], errors="coerce").fillna(0)
    d["more"] = d.high - d.low
    d["pos"] = range(len(d), 0, -1)
    return d.round(3)


if __name__ == "__main__":
    write_table(arms(), __file__, "arms")
    write_table(dead(), __file__, "dead")
