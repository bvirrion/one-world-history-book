"""Chapter 48 of Book 1: military dead of 1914-1918 as a share of the population before the war (rows of Book 7)."""
from cited import load_cited
from figout import write_table


def dead():
    d = load_cited(__file__, "dead").drop(columns="ledger")
    d["share"] = d.share.astype(float)
    d.insert(0, "pos", range(len(d), 0, -1))
    return d[["pos", "share"]]


if __name__ == "__main__":
    write_table(dead(), __file__, "dead")
