"""Free colonists and slaves at the Cape: Theal's totals from the yearly rolls (1687, 1754, 1791) and Unesco V, ch. 23, for about 1800."""
from cited import load_cited
from figout import write_table


def cape():
    d = load_cited(__file__, "cape").drop(columns=["ledger"])
    for c in ("free", "slaves"):
        d[c + "k"] = (d[c] / 1000).round(2)
    d["i"] = range(1, len(d) + 1)
    return d


if __name__ == "__main__":
    write_table(cape()[["i", "freek", "slavesk"]], __file__, "cape")
