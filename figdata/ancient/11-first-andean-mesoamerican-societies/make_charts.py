"""Maize in samples from the Norte Chico; volumes of earth and stone works."""
from cited import load_cited
from figout import write_table


def maize():
    d = load_cited(__file__, "maize")
    d["row"] = range(len(d), 0, -1)
    return d[["kind", "samples", "positive", "percent", "row"]]


def volumes():
    d = load_cited(__file__, "volumes")
    d["row"] = range(len(d), 0, -1)
    return d[["work", "volume", "row"]]


if __name__ == "__main__":
    write_table(maize(), __file__, "maize")
    write_table(volumes(), __file__, "volumes")
