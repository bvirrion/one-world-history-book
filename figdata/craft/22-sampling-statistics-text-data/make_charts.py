"""Charts of chapter 22: drawing 50 names from a register; five elections; words in ten texts; "upon" in The Federalist."""
from math import comb
from pathlib import Path

import pandas as pd

from cited import load_cited
from econdata import _need, DER
from figout import write_table
from words import GROUPS, TEXTS, load, per_thousand

HERE = Path(__file__).resolve().parent
PEOPLE, SLAVES, DRAWN = 462, 25, 50


def draws(n=DRAWN):
    """Chance, in 100, of finding k slaves among n names drawn without returning them."""
    p = [100 * comb(SLAVES, k) * comb(PEOPLE - SLAVES, n - k) / comb(PEOPLE, n) for k in range(SLAVES + 1)]
    return pd.DataFrame({"k": range(SLAVES + 1), "p": [round(x, 1) for x in p]})


def elections():
    """Votes of the NSDAP (cited) against the yearly rate of unemployment (JST database)."""
    votes = load_cited(__file__, "votes")
    u = pd.read_csv(_need(DER / "jst_r6.csv"))
    u = u[u["country"] == "Germany"].set_index("year")["unemp"]
    votes["unemp"] = [round(float(u[int(y)]), 1) for y in votes["year"]]
    return votes[["unemp", "nsdap", "label"]]


def rates():
    rows = []
    for i, t in enumerate(TEXTS):
        w = load(t)
        rows.append({"row": len(TEXTS) - i, "right": round(per_thousand(w, GROUPS["right"]), 1),
                     "free": round(per_thousand(w, GROUPS["free"]), 1)})
    return pd.DataFrame(rows)


def federalist():
    return pd.read_csv(HERE / "src" / "federalist.csv")


def upon(author):
    d = federalist()
    d = d[d["author"] == author]
    return pd.DataFrame({"paper": d["paper"], "rate": (1000 * d["upon"] / d["words"]).round(2)})


if __name__ == "__main__":
    write_table(draws().head(10), __file__, "draws")
    write_table(elections(), __file__, "elections")
    write_table(rates(), __file__, "rates")
    for a in ("hamilton", "madison", "disputed"):
        write_table(upon(a), __file__, "upon-" + a)
