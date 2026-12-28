"""The British public debt 1697-1775 as Adam Smith gives it."""
from cited import load_cited
from figout import write_table


def debt():
    return load_cited(__file__, "debt").drop(columns=["ledger"])


if __name__ == "__main__":
    write_table(debt(), __file__, "debt")
