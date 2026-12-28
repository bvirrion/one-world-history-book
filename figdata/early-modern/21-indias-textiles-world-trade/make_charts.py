"""Pieces of Indian cloth sent to Europe by the English company (three regions) and the Dutch, 1665-1759."""
from cited import load_cited
from figout import write_table


def pieces():
    d = load_cited(__file__, "pieces").drop(columns="ledger")
    d["mid"] = d["start"] + 2.5
    for c in ("bengal", "madras", "bombay", "voc"):
        d[c] = (d[c] / 1000).round(1)
    return d


if __name__ == "__main__":
    write_table(pieces(), __file__, "pieces")
