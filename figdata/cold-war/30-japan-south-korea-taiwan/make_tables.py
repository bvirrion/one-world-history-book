"""Output per person (Maddison 2023), exports (WDI, PWT), investment (PWT) and a growth account (PWT, own calculation)."""
import numpy as np
import pandas as pd
from econdata import maddison, pwt, wdi
from figout import write_table

COUNTRIES = {"JPN": "japan", "KOR": "korea", "TWN": "taiwan"}
CAPITAL_WEIGHT = 0.4       # the same for every country, stated in the text
ACCOUNTS = [("Japan", "JPN", 1955, 1973), ("South Korea", "KOR", 1965, 1990), ("Taiwan", "TWN", 1965, 1990),
            ("United States", "USA", 1965, 1990), ("Mexico", "MEX", 1965, 1990)]


def income():
    d = maddison()
    d = d[d.iso3.isin([*COUNTRIES, "GBR"]) & d.year.between(1950, 1991)]
    return d.pivot(index="year", columns="iso3", values="gdppc").rename(columns={**COUNTRIES, "GBR": "uk"}).round(0).reset_index()


def exports():
    d = wdi("NE.EXP.GNFS.ZS", isos=["KOR"], since=1960, until=1991)[["year", "value"]]
    return d.sort_values("year").round(2)


def investment():
    p = pwt()
    p = p[p.iso3.isin(COUNTRIES) & p.year.between(1951, 1990)].pivot(index="year", columns="iso3", values="csh_i")
    return (100 * p).rename(columns=COUNTRIES).round(1).reset_index()


def accounts(weight=CAPITAL_WEIGHT):
    p, rows = pwt(), []
    for name, iso, a, b in ACCOUNTS:
        q = p[p.iso3 == iso].set_index("year")
        rate = lambda s: 100 * np.log(s[b] / s[a]) / (b - a)
        out, cap = rate(q.rgdpna), weight * rate(q.rnna)
        hours, school = (1 - weight) * rate(q.emp * q.avh), (1 - weight) * rate(q.hc)
        rows.append((name, "%d--%d" % (a, b), out, cap, hours, school, out - cap - hours - school))
    return pd.DataFrame(rows, columns=["country", "years", "output", "capital", "hours", "schooling", "residual"]).round(1)


if __name__ == "__main__":
    write_table(income(), __file__, "income")
    write_table(exports(), __file__, "exports")
    write_table(investment(), __file__, "investment")
    write_table(accounts(), __file__, "accounts")
