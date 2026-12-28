"""Soviet Union 1980-1991: price of crude oil (SSB), money and prices, goods in the shops (Shleifer and Vishny, 1991)."""
from cited import load_cited
from econdata import maddison
from figout import write_table


def table(name):
    d = load_cited(__file__, name)
    d["year"] = d.year.str[1:].astype(int)
    return d.drop(columns="ledger")


def index(column, a, b):
    """Level at the end of year b, with the end of year a = 100, from yearly growth in per cent."""
    d = table("money").set_index("year")[column]
    x = 100.0
    for y in range(a + 1, b + 1):
        x *= 1 + d[y] / 100
    return x


def gdp():
    return maddison(["SUN"], 1980, 1991).set_index("year")["gdppc"].round(0)


if __name__ == "__main__":
    for n in ("oil", "money", "stock"):
        write_table(table(n), __file__, n)
