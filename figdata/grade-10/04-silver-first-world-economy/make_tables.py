"""Silver at Seville beside prices in Spain and England; and five estimates of the silver that reached China."""
from cited import load_cited
from figout import write_table


def seville():
    return load_cited(__file__, "seville").drop(columns=["ledger", "period"])


def prices():
    return load_cited(__file__, "prices").drop(columns=["ledger", "period"])


def china():
    d = load_cited(__file__, "china").drop(columns=["ledger"])
    t = d.pivot(index="author", columns="origin", values="tonnes").loc[list(dict.fromkeys(d.author))].reset_index()
    t["total"] = t.japan + t.america
    t["row"] = range(len(t), 0, -1)
    return t


if __name__ == "__main__":
    write_table(seville(), __file__, "seville")
    write_table(prices(), __file__, "prices")
    c = china()
    write_table(c.drop(columns=["author"]), __file__, "china")
    print(c.to_string())
