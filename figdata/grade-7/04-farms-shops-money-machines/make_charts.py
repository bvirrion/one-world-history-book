"""What a well-paid workman ate in a day, in calories (Allen's basket)."""
from cited import load_cited
from figout import write_table


def calories():
    d = load_cited(__file__, "calories")
    d["pos"] = range(len(d), 0, -1)
    return d[["pos", "kcal"]]


if __name__ == "__main__":
    write_table(calories(), __file__, "calories")
