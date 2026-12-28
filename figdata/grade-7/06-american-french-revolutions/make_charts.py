"""What 100 livres in assignats bought in coin at Paris, month by month, 1791 to 1795."""
from cited import load_cited
from figout import write_table


def assignat():
    d = load_cited(__file__, "assignat")
    d["t"] = [int(m[:4]) + (int(m[5:]) - 0.5) / 12 for m in d["month"]]
    return d[["t", "value"]]


if __name__ == "__main__":
    write_table(assignat(), __file__, "assignat")
