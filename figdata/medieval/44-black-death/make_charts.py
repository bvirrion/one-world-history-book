"""Priests put into parishes in a usual year and in 1349 (Gasquet); income per head by ten-year averages (Maddison)."""
from cited import load_cited
from econdata import maddison
from figout import write_table
import pandas as pd

LANDS = {"GBR": "england", "FRA": "france", "ESP": "spain"}


def decades():
    d = maddison(list(LANDS), since=1300)
    d = d[d.year < 1410]
    d = d.assign(year=d.year // 10 * 10 + 5)
    t = d.pivot_table(index="year", columns="iso3", values="gdppc", aggfunc="mean").rename(columns=LANDS)
    return t.round(0).astype(int).reset_index()


if __name__ == "__main__":
    r = load_cited(__file__, "livings").drop(columns=["ledger"])
    r["y"] = range(len(r), 0, -1)
    write_table(r, __file__, "livings")
    write_table(decades(), __file__, "income")
