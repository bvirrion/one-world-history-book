"""Chapter 37: cost of Project Apollo by part, 1960-1973 (Dreier, The Planetary Society, 2019, table)."""
from cited import load_cited
from figout import write_table


def cost():
    d = load_cited(__file__, "cost").drop(columns="ledger")
    d["pos"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(cost(), __file__, "cost")
