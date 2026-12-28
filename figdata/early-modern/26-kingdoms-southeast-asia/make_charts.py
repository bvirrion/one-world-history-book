"""Indian cotton cloth imported into Southeast Asia, thousand pieces a year (Reid, table 1, last column)."""
from cited import load_cited
from figout import write_table


def table():
    return load_cited(__file__, "cloth").drop(columns="ledger")


if __name__ == "__main__":
    write_table(table(), __file__, "cloth")
