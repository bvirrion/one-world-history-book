"""Spaniards and their allies in four actions, as the sources count them."""
from cited import load_cited
from figout import write_table


def forces():
    d = load_cited(__file__, "forces").drop(columns=["ledger", "action"])
    d["ratio"] = (d.allies / d.spaniards).round(0)
    d["row"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(forces(), __file__, "forces")
