"""Prices in Istanbul counted in coins and counted in silver, by decade (Pamuk's index, 1469 = 1)."""
from cited import load_cited
from figout import write_table


def prices():
    d = load_cited(__file__, "prices").drop(columns="ledger")
    d["year"] = d["decade"] + 5
    return d


if __name__ == "__main__":
    write_table(prices(), __file__, "prices")
