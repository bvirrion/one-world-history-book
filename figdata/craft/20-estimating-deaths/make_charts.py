"""Charts of chapter 20: China 1958-61 under different shares of registered deaths; deaths registered in Bengal month by month."""
import pandas as pd
from cited import load_cited
from figout import write_table

PEOPLE = 660  # million, row cwd:glf-pop


def excess(share_normal, share_famine):
    """Excess deaths of 1958-61 in million, when only these shares of all deaths were registered."""
    d = load_cited(__file__, "china")
    rate = dict(zip(d["year"].astype(int), d["rate"].astype(float)))
    true = sum(rate[y] for y in (1958, 1959, 1960, 1961)) / share_famine
    return (true - 4 * rate[1957] / share_normal) * PEOPLE / 1000


def china():
    """One line for each share in a normal year; the share in the famine years is never higher than that."""
    rows = []
    for p in range(100, 54, -5):
        row = [p]
        for normal in (100, 90, 80):
            row.append(round(excess(normal / 100, p / 100), 1) if p <= normal else "nan")
        rows.append(row)
    return pd.DataFrame(rows, columns=["share", "all", "ninety", "eighty"])


def bengal():
    d = load_cited(__file__, "bengal")
    d["month"] = range(len(d))
    return d[["month", "deaths", "normal"]]


if __name__ == "__main__":
    write_table(china(), __file__, "china")
    write_table(bengal(), __file__, "bengal")
