"""Deaths of the spring of 1936, killings behind the lines by author, and output per person in Spain."""
import pandas as pd

from cited import load_cited
from econdata import maddison
from figout import write_table

GROUPS = ["right", "left", "police and soldiers", "other or unknown"]


def spring():
    d = load_cited(__file__, "spring")[["side", "group", "deaths"]].copy()
    d["deaths"] = d.deaths.astype(int)
    d = d.pivot(index="group", columns="side", values="deaths").loc[GROUPS].reset_index()
    d.insert(0, "pos", range(1, 5))
    return d[["pos", "victims", "responsible"]]


def killed():
    """Bars from below: for each author the Nationalist bar (war and after), then the Republican zone; thousands."""
    d = load_cited(__file__, "killed")[["republican", "nationalist", "after"]].astype(int) / 1000
    payne, ledesma = (d.iloc[i] for i in (0, 1))
    rows = [(1, 0, ledesma.nationalist, ledesma.after), (2, ledesma.republican, 0, 0),
            (4, 0, payne.nationalist, payne.after), (5, payne.republican, 0, 0)]
    return pd.DataFrame(rows, columns=["row", "republican", "war", "after"])


def income():
    m = maddison()
    d = m[(m.iso3 == "ESP") & m.year.between(1925, 1955)][["year", "gdppc"]].copy()
    d["gdppc"] = d.gdppc.round(0).astype(int)
    return d.sort_values("year").reset_index(drop=True)


if __name__ == "__main__":
    write_table(spring(), __file__, "spring")
    write_table(killed(), __file__, "killed")
    write_table(income(), __file__, "income")
