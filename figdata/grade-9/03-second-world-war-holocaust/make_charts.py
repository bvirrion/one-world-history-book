"""Chapter 50 of Book 1: dead of the Second World War in seven countries, soldiers and civilians (rows of Book 7)."""
from cited import load_cited
from figout import write_table


def dead():
    d = load_cited(__file__, "dead").drop(columns="ledger").replace("", "0").fillna("0")
    for c in ("military", "civilian", "undivided"):
        d[c] = d[c].astype(float)
    d.insert(0, "pos", range(len(d), 0, -1))
    return d[["pos", "military", "civilian", "undivided"]]


if __name__ == "__main__":
    write_table(dead(), __file__, "dead")
