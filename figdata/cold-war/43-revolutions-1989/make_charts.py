"""East Germans who moved west, by month of 1989 (Chronik der Mauer); Polish prices, month on month (Lipton and Sachs, 1990)."""
from cited import load_cited
from figout import write_table


def table(name):
    d = load_cited(__file__, name)
    d["month"] = d.month.str[1:].astype(int)
    return d.drop(columns="ledger")


def level(a, b):
    """Prices at the end of month b, with the end of month a = 1 (month 1 is January 1989)."""
    d = table("prices").set_index("month").change
    x = 1.0
    for m in range(a + 1, b + 1):
        x *= 1 + d[m] / 100
    return x


if __name__ == "__main__":
    d = table("leave")
    d["thousands"] = (d.persons / 1000).round(1)
    write_table(d[["month", "thousands"]], __file__, "leave")
    write_table(table("prices"), __file__, "prices")
