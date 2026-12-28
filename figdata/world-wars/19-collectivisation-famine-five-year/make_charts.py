"""Famine losses by region, Ukraine's grain, and indexes of Soviet industrial production."""
import pandas as pd

from cited import load_cited
from figout import write_table


def losses():
    """Excess deaths 1932-34 per 1,000 people, highest at the top of the axis (rows numbered from below)."""
    d = load_cited(__file__, "losses")[["region", "rate"]].copy()
    d["rate"] = d.rate.astype(float)
    d = d.sort_values("rate").reset_index(drop=True)
    d.insert(0, "row", range(1, len(d) + 1))
    return d[["row", "rate"]]


def grain():
    """Harvest of Ukraine split into what the state took and what stayed, million tonnes."""
    d = load_cited(__file__, "grain")[["year", "harvest", "taken"]].astype(float)
    d["year"] = d.year.astype(int)
    d["left"] = (d.harvest - d.taken).round(1)
    return d[["year", "taken", "left"]]


def industry():
    """Industrial production, 1927/28 = 100; the base year is drawn at 1928."""
    d = load_cited(__file__, "industry")[["year", "official", "moorsteen", "nutter", "jasny"]].astype(int)
    base = pd.DataFrame([[1928, 100, 100, 100, 100]], columns=d.columns)
    return pd.concat([base, d], ignore_index=True)


if __name__ == "__main__":
    write_table(losses(), __file__, "losses")
    write_table(grain(), __file__, "grain")
    write_table(industry(), __file__, "industry")
