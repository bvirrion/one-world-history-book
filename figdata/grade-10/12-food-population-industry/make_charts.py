"""Births and deaths in Iceland 1782-1787 (Wieners and Halfdanarson 2024) and published estimates of the people of the world (US Census Bureau)."""
from cited import load_cited
from figout import write_table


def iceland():
    return load_cited(__file__, "iceland").drop(columns=["ledger"])


def world():
    t = load_cited(__file__, "world").drop(columns=["ledger"])
    t["span"] = t["high"] - t["low"]
    return t


if __name__ == "__main__":
    write_table(iceland(), __file__, "iceland")
    write_table(world(), __file__, "world")
