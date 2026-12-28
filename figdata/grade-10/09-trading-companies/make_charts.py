"""Dividends of the Dutch East India Company by decade, 1610-1699, per cent of the original share."""
from cited import load_cited
from figout import write_table


def dividends():
    t = load_cited(__file__, "dividends").drop(columns=["ledger"])
    t["i"] = range(1, len(t) + 1)
    return t[["i", "decade", "spices", "cash", "bonds"]]


if __name__ == "__main__":
    write_table(dividends(), __file__, "dividends")
