"""Ranges of population about 1450-1519, in millions, highest first."""
from cited import load_cited
from figout import write_table


def people():
    d = load_cited(__file__, "people").drop(columns=["ledger"])
    d = d.sort_values(["high", "low"], ascending=False).reset_index(drop=True)
    d["row"] = range(len(d), 0, -1)
    d["mid"] = ((d.low + d.high) / 2).round(2)
    d["half"] = ((d.high - d.low) / 2).round(2)
    return d


if __name__ == "__main__":
    t = people()
    t2 = t.drop(columns=["place"])
    write_table(t2[(t2.half > 0) & (t2.row > 7)], __file__, "china")
    write_table(t2[(t2.half > 0) & (t2.row < 8)], __file__, "america")
    write_table(t2[t2.half == 0], __file__, "single")
    print(t.to_string())
