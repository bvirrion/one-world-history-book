"""Yearly hire in barley set by Hammurabi's laws; mean flow of the Euphrates in the growing season (Adams 1981)."""
from cited import load_cited
from figout import write_table


def hire():
    d = load_cited(__file__, "hire")
    d["row"] = range(1, len(d) + 1)
    return d[["item", "gur", "row"]]


def euphrates():
    d = load_cited(__file__, "euphrates")
    d["row"] = range(1, len(d) + 1)
    return d[["month", "flow", "row"]]


if __name__ == "__main__":
    write_table(hire(), __file__, "hire")
    write_table(euphrates(), __file__, "euphrates")
