"""Income per person in Italy, France and Spain, 1913-1939 (Maddison), and members of the Fascist movement (De Felice)."""
import pandas as pd
from cited import load_cited
from econdata import maddison
from figout import write_table


def income():
    m = maddison()
    m = m[m.iso3.isin(["ITA", "FRA", "ESP"]) & m.year.between(1913, 1939)]
    d = m.pivot(index="year", columns="iso3", values="gdppc").round(0).reset_index()
    d.columns = [str(c).lower() for c in d.columns]
    return d


def members():
    """Members in thousands, by position on the axis (the dates are the labels of the ticks)."""
    d = load_cited(__file__, "members")
    n = d.members.astype(str).str.replace(",", "").astype(float)
    return pd.DataFrame({"pos": range(1, len(n) + 1), "members": (n / 1000).round(1)})


if __name__ == "__main__":
    write_table(income(), __file__, "income")
    write_table(members(), __file__, "members")
