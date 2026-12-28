"""British debt 1755-1775 (Smith) and the losses of the Seven Years' War as the powers counted them (Frederick II)."""
from cited import load_cited
from figout import write_table


def debt():
    return load_cited(__file__, "debt")[["year", "debt"]]


def dead():
    t = load_cited(__file__, "dead").drop(columns="ledger")
    t["y"] = range(len(t), 0, -1)
    return t


if __name__ == "__main__":
    write_table(debt(), __file__, "debt")
    write_table(dead()[["y", "dead"]], __file__, "dead")
