"""People embarked for the Americas, 1501-1875, by the flag of the ship, in millions."""
from cited import load_cited
from figout import write_table


def flags():
    t = load_cited(__file__, "flags").drop(columns=["ledger", "flag"])
    t["i"] = range(len(t), 0, -1)
    t["million"] = (t.people / 1e6).round(3)
    return t[["i", "million"]]


if __name__ == "__main__":
    write_table(flags(), __file__, "flags")
