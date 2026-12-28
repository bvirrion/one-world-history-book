"""Money received and spent by the French treasury in four years."""
from cited import load_cited
from figout import write_table


def budget():
    d = load_cited(__file__, "budget")
    d["pos"] = range(1, len(d) + 1)
    return d[["pos", "received", "spent"]]


if __name__ == "__main__":
    write_table(budget(), __file__, "budget")
