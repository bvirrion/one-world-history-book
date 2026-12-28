"""Slaves (or nobi) in each hundred people of nine societies; each number is one count or one historian's estimate."""
from cited import load_cited
from figout import write_table


def shares():
    d = load_cited(__file__, "shares").drop(columns=["ledger"])
    d["i"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(shares()[["i", "share"]], __file__, "shares")
