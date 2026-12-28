"""Households of Istanbul and Galata by community in the Ottoman count of 1477."""
from cited import load_cited
from figout import write_table


def households():
    d = load_cited(__file__, "households1477").drop(columns=["ledger", "community"])
    d = d.astype(int)
    d.insert(0, "row", range(1, len(d) + 1))
    return d


if __name__ == "__main__":
    write_table(households(), __file__, "households1477")
