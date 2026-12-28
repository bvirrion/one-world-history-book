"""Chapter 25 of Book 6: the Ottoman budget of 1910-11; the dead of 1895 in seven towns, Ottoman figures beside European ones."""
from cited import load_cited
from figout import write_table


def budget():
    d = load_cited(__file__, "budget")
    d["row"] = range(len(d), 0, -1)
    return d[["row", "item", "amount", "share"]]


def lepsius():
    d = load_cited(__file__, "lepsius")
    d["row"] = range(1, len(d) + 1)
    return d[["row", "town", "ottoman", "european"]]


if __name__ == "__main__":
    write_table(budget(), __file__, "budget")
    write_table(lepsius(), __file__, "lepsius")
