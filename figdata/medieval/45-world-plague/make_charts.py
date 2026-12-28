"""Income per head by ten-year averages, 1340-1509: England, Holland, Poland, China (Maddison Project 2023)."""
from econdata import maddison
from figout import write_table

LANDS = {"GBR": "england", "NLD": "holland", "POL": "poland", "CHN": "china"}


def decades():
    d = maddison(list(LANDS), since=1340)
    d = d[d.year < 1510].dropna(subset=["gdppc"])
    d = d.assign(year=d.year // 10 * 10 + 5)
    t = d.pivot_table(index="year", columns="iso3", values="gdppc", aggfunc="mean").rename(columns=LANDS)
    return t.round(0).astype("Int64").reset_index()


if __name__ == "__main__":
    write_table(decades(), __file__, "income")
