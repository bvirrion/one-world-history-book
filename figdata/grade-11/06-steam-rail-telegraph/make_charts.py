"""Chapter 20 of Book 2: railway open per 10,000 people in 1907 (Encyclopaedia Britannica 1911, table VII), miles turned into km; days on three routes."""
from cited import load_cited
from figout import write_table

MILE = 1.609344


def density():
    d = load_cited(__file__, "density")
    d["km"] = (d.per10000 * MILE).round(2)
    d["y"] = range(1, len(d) + 1)
    return d[["y", "km"]]


def days():
    d = load_cited(__file__, "days")
    d["n"] = range(1, len(d) + 1)
    return d[["n", "before", "after"]]


if __name__ == "__main__":
    write_table(days(), __file__, "days")
    write_table(density(), __file__, "density")
