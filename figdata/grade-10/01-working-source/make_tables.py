"""Size of the Ottoman army of 1453 according to seven texts, and the largest army of the pay registers."""
from cited import load_cited
from figout import write_table


def army():
    d = load_cited(__file__, "army1453").drop(columns=["ledger"]).astype(int)
    d["thousand"] = d.men / 1000
    d["y"] = range(len(d), 0, -1)
    return d[["y", "thousand"]]


if __name__ == "__main__":
    write_table(army(), __file__, "army1453")
