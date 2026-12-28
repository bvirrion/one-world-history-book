"""Silver of Potosí and Zacatecas and its arrival at Seville; prices in three countries; coinage of Mexico."""
from cited import load_cited
from figout import write_table


def silver():
    return load_cited(__file__, "silver").drop(columns=["ledger", "period"])


def prices():
    return load_cited(__file__, "prices").drop(columns=["ledger", "period"])


def mexico():
    return load_cited(__file__, "mexico").drop(columns=["ledger", "decade"])


if __name__ == "__main__":
    s = silver()
    write_table(s[["year", "potosi", "seville"]], __file__, "silver")
    write_table(s[["year", "zacatecas"]].dropna(), __file__, "zacatecas")
    write_table(prices(), __file__, "prices")
    write_table(mexico(), __file__, "mexico")
