"""The assignat in coin, month by month (official table of 1797), and death sentences of the Terror by kind of people (Greer)."""
from cited import load_cited
from figout import write_table


def assignat():
    d = load_cited(__file__, "assignat")
    y, m = d.month.str[:4].astype(int), d.month.str[5:].astype(int)
    d["t"] = (y + (m - 0.5) / 12).round(3)
    return d[["t", "value"]]


def greer():
    d = load_cited(__file__, "greer")
    d["y"] = range(len(d), 0, -1)
    return d[["y", "share"]]


if __name__ == "__main__":
    write_table(assignat(), __file__, "assignat")
    write_table(greer(), __file__, "greer")
