"""Votes 1924-1933, unemployment and wages in Germany, output per person 1913-1939 (Maddison)."""
import pandas as pd
from cited import load_cited
from econdata import jst, maddison
from figout import write_table


def votes():
    """The date of each election becomes a decimal year (day of the year / 365)."""
    d = load_cited(__file__, "votes")
    t = pd.to_datetime(d.date, format="%d %B %Y")
    d["year"] = (t.dt.year + t.dt.dayofyear / 365).round(2)
    return d[["year", "nsdap", "kpd", "spd", "centre", "turnout"]]


def wages():
    """Wage indices (Berghahn, 1928 = 100) with unemployment as a share of the labour force (JST)."""
    d = load_cited(__file__, "wages")[["year", "hourly", "weekly", "cost", "real"]]
    j = jst()
    j = j[(j.iso3 == "DEU") & j.year.between(1925, 1939)][["year", "unemp"]].round(1)
    return d.merge(j, on="year")


def income():
    m = maddison()
    m = m[m.iso3.isin(["DEU", "GBR", "USA"]) & m.year.between(1913, 1939)]
    d = m.pivot(index="year", columns="iso3", values="gdppc").round(0).reset_index()
    d.columns = [str(c).lower() for c in d.columns]
    return d


if __name__ == "__main__":
    write_table(votes(), __file__, "votes")
    write_table(wages(), __file__, "wages")
    write_table(income(), __file__, "income")
