"""Votes and unemployment in Germany 1924-1933; output per person and real wages 1928-1938 (indices, 1928 = 100)."""
import pandas as pd
from cited import load_cited
from econdata import jst, maddison
from figout import write_table


def votes():
    """The date of each election becomes a decimal year (day of the year / 365)."""
    d = load_cited(__file__, "votes")
    t = pd.to_datetime(d.date, format="%d %B %Y")
    d["year"] = (t.dt.year + t.dt.dayofyear / 365).round(2)
    return d[["year", "nsdap", "kpd", "spd", "centre"]]


def unemployment():
    """Unemployed, per cent of the whole labour force (JST), placed in the middle of the year."""
    j = jst()
    j = j[(j.iso3 == "DEU") & j.year.between(1924, 1938)][["year", "unemp"]].dropna().round(1)
    j["mid"] = j.year + 0.5
    return j[["year", "mid", "unemp"]]


def gains():
    """Output per person in Germany and Italy (Maddison) and the real weekly wage in Germany (Berghahn), 1928 = 100."""
    m = maddison()
    m = m[m.iso3.isin(["DEU", "ITA"]) & m.year.between(1928, 1938)].pivot(index="year", columns="iso3", values="gdppc")
    m = (100 * m / m.loc[1928]).round(1)
    w = load_cited(__file__, "wages").set_index("year").real
    m["wage"] = w
    d = m.reset_index()
    d.columns = ["year", "germany", "italy", "wage"]
    return d


if __name__ == "__main__":
    write_table(votes(), __file__, "votes")
    write_table(unemployment(), __file__, "unemployment")
    write_table(gains(), __file__, "gains")
