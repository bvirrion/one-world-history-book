"""Chapter 46 of Book 1: land held in Africa by European powers in 1875 and in 1910, million km2 (rows of Book 6)."""
from cited import load_cited
from figout import write_table


def area():
    a = load_cited(__file__, "area")
    a["row"] = range(1, len(a) + 1)
    for y in ("first", "last"):
        a[y] = [round(float(x) * 2.589988 / 1000, 1) for x in a[y]]
    return a[["row", "first", "last"]]


if __name__ == "__main__":
    write_table(area(), __file__, "area")
