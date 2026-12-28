"""Slaves shipped from five African coasts in three half-centuries (voyages of the 2010 database, Manning et al. 2015, Table 2c)."""
from cited import load_cited
from figout import write_table


def coasts():
    d = load_cited(__file__, "coasts").drop(columns=["ledger"])
    for c in ("first", "second", "third"):
        d[c + "k"] = (d[c] / 1000).round(1)
    d["i"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(coasts()[["i", "firstk", "secondk", "thirdk"]], __file__, "coasts")
