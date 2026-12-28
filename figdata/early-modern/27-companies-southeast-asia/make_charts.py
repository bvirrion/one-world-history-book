"""Goods the Dutch company expected to sell in Europe, plan of 1795, thousand florins (Raffles 1817, introduction)."""
from cited import load_cited
from figout import write_table


def table():
    return load_cited(__file__, "goods").drop(columns="ledger")


if __name__ == "__main__":
    t = table().iloc[::-1].reset_index(drop=True)
    t.insert(0, "pos", range(1, len(t) + 1))
    write_table(t[["pos", "florins"]], __file__, "goods")
