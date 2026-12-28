"""Book 2, chapter 29: government spending in per cent of GDP, 1913-1918 (Broadberry and Harrison, rows of Book 7)."""
from cited import load_cited
from figout import write_table


def spending():
    d = load_cited(__file__, "spending").drop(columns="ledger").set_index("country").astype(float).T
    d.columns = ["uk", "fr", "de", "us"]
    d.insert(0, "year", [int(c[1:]) for c in d.index])
    return d.reset_index(drop=True)


if __name__ == "__main__":
    write_table(spending(), __file__, "spending")
