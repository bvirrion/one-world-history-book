"""Assessed revenue of twelve Mughal provinces about 1595, from the Ain-i Akbari (dams, 40 to the rupee)."""
from cited import load_cited
from figout import write_table


def revenue():
    d = load_cited(__file__, "revenue").drop(columns="ledger")
    d["millions"] = (d["dams"] / 40 / 1e6).round(2)
    d["order"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(revenue(), __file__, "revenue")
