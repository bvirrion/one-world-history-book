"""Janissaries on the pay rolls and holders of a Mughal rank, by date (thousands)."""
from cited import load_cited
from figout import write_table


def paid():
    d = load_cited(__file__, "paid").drop(columns=["ledger", "when"])
    d["k"] = d.janissaries / 1000
    d["row"] = range(len(d), 0, -1)
    return d


def mansab():
    d = load_cited(__file__, "mansab").drop(columns=["ledger", "when"])
    d["k"] = d.officers / 1000
    d["row"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(paid(), __file__, "paid")
    write_table(mansab(), __file__, "mansab")
