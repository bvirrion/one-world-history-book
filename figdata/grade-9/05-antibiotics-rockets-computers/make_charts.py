"""Chapter 52 of Book 1: parts on one chip, 1964-1989 (rows of Book 8)."""
from cited import load_cited
from figout import write_table


def chips():
    d = load_cited(__file__, "chips").drop(columns=["ledger", "kind"])
    return d.astype(int)


if __name__ == "__main__":
    write_table(chips(), __file__, "chips")
