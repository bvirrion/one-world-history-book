"""Seven scholars on the people of central Mexico in 1519, in millions."""
from cited import load_cited
from figout import write_table


def authors():
    d = load_cited(__file__, "mexico").drop(columns=["ledger"])
    d["row"] = range(len(d), 0, -1)
    d["mid"] = ((d.low + d.high) / 2).round(2)
    d["half"] = ((d.high - d.low) / 2).round(2)
    return d


if __name__ == "__main__":
    t = authors()
    u = t.drop(columns=["author"])
    write_table(u[u.half > 0], __file__, "ranges")
    write_table(u[u.half == 0], __file__, "single")
    print(t.to_string())
