"""Slave trades out of Africa by century (Lovejoy, Allen) and ranges for five trades, 1500-1800."""
from cited import load_cited
from figout import write_table


def africa():
    d = load_cited(__file__, "africa")
    t = d.pivot(index="century", columns="trade", values="thousand").reset_index()
    t.columns.name = None
    return t.rename(columns={"Sahara": "sahara", "Red Sea and East Africa": "east", "Europeans": "europeans"})


def ranges():
    d = load_cited(__file__, "ranges").drop(columns=["ledger"])
    d["i"] = range(len(d), 0, -1)
    d["width"] = (d["high"] - d["low"]).clip(lower=0.06).round(2)
    return d


if __name__ == "__main__":
    t = africa()
    t["i"] = range(1, len(t) + 1)
    write_table(t[["i", "sahara", "east", "europeans"]], __file__, "africa")
    write_table(ranges()[["i", "low", "width"]], __file__, "ranges")
