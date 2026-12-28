"""Chapter 49 of Book 1: votes for four parties in Germany, 1924-1933 (rows of Book 7)."""
import pandas as pd
from cited import load_cited
from figout import write_table


def votes():
    """The date of each election becomes a decimal year (day of the year / 365)."""
    d = load_cited(__file__, "votes")
    t = pd.to_datetime(d.date, format="%d %B %Y")
    d["year"] = (t.dt.year + t.dt.dayofyear / 365).round(2)
    return d[["year", "nsdap", "kpd", "spd", "centre"]]


if __name__ == "__main__":
    write_table(votes(), __file__, "votes")
