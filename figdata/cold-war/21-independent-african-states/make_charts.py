"""Lowest and highest estimates of the dead in five events, thousands (sources in the ledger, rows cwd:afr-*)."""
import pandas as pd
from figout import write_table

TOLLS = [  # event, low, high
    ("Burundi 1972", 100, 300), ("Ethiopia 1972--1973, famine", 40, 200), ("Ethiopia 1983--1985, famine", 400, 1000),
    ("Uganda 1971--1979", 100, 300), ("Nigeria 1967--1970", 1000, 3000),
]


def tolls():
    return pd.DataFrame([(i, lo, hi, hi - lo) for i, (_, lo, hi) in enumerate(TOLLS, 1)], columns=["pos", "low", "high", "span"])


if __name__ == "__main__":
    write_table(tolls(), __file__, "tolls")
