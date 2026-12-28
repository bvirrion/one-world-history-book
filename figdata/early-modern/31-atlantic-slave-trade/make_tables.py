"""People embarked in Africa by quarter-century and flag, 1501-1800 (SlaveVoyages, estimates page)."""
from cited import load_cited
from figout import write_table


def flags():
    d = load_cited(__file__, "flags").drop(columns=["ledger"])
    for c in ("portugal", "britain", "france", "others", "total"):
        d[c + "k"] = (d[c] / 1000).round(1)
    d["i"] = range(1, len(d) + 1)
    return d


if __name__ == "__main__":
    write_table(flags()[["i", "portugalk", "britaink", "francek", "othersk"]], __file__, "flags")
