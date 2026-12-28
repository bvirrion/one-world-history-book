"""Chapter 44 of Book 1: captives embarked for the Americas in each quarter of a century, thousands (rows of Book 6)."""
from cited import load_cited
from figout import write_table


def embarked():
    d = load_cited(__file__, "embarked")
    d["n"] = range(1, len(d) + 1)
    d["thousand"] = [int(round(float(x), 0)) for x in d["thousand"]]
    return d[["n", "mid", "thousand"]]


if __name__ == "__main__":
    write_table(embarked(), __file__, "embarked")
