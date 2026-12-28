"""Chapter 1 of Book 6: the assignat in coin, month by month (official table of 1797); bread in the wages of Paris, 1789."""
from cited import load_cited
from figout import write_table


def assignat():
    d = load_cited(__file__, "assignat")
    y = d.month.str[:4].astype(int)
    m = d.month.str[5:].astype(int)
    d["t"] = (y + (m - 0.5) / 12).round(3)
    return d[["t", "value"]]


def bread():
    d = load_cited(__file__, "bread")
    d = d.iloc[::-1].reset_index(drop=True)
    d["row"] = range(1, len(d) + 1)
    return d[["row", "share"]]


if __name__ == "__main__":
    write_table(assignat(), __file__, "assignat")
    write_table(bread(), __file__, "bread")
