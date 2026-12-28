"""Copies ordered by eighteen French booksellers from the general stock of a Swiss publisher, 1769-1789 (Darnton 2015)."""
from cited import load_cited
from figout import write_table


def orders():
    t = load_cited(__file__, "orders").drop(columns=["ledger"])
    t["y"] = range(len(t), 0, -1)
    return t[["y", "copies", "book"]]


if __name__ == "__main__":
    write_table(orders(), __file__, "orders")
