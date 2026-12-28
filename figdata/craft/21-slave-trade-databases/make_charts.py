"""Charts of chapter 21: share of embarkations documented by named voyages, by flag; three series for the Sahara."""
from cited import load_cited
from figout import write_table


def coverage():
    d = load_cited(__file__, "coverage")
    d["row"] = range(len(d), 0, -1)
    return d[["row", "share"]]


def sahara():
    d = load_cited(__file__, "sahara")
    return d[["year", "mauny", "austen", "lovejoy"]]


if __name__ == "__main__":
    write_table(coverage(), __file__, "coverage")
    write_table(sahara(), __file__, "sahara")
