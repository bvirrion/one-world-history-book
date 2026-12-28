"""Chapter 19 of Book 2: energy per person (Wrigley), two series of real wages (Clark, Allen), the young in cotton mills (Galbi)."""
import pandas as pd
from cited import load_cited
from figout import write_table


def energy():
    e = load_cited(__file__, "energy")
    return pd.DataFrame({"decade": e.decade, "organic": (e.people + e.animals + e.wood + e.wind + e.water) / 1000,
                         "coal": e.coal / 1000}).round(2)


def wages():
    w = load_cited(__file__, "clark")
    both = w.craftsmen + w.helpers
    a = load_cited(__file__, "allen").allen
    return pd.DataFrame({"mid": w.decade.str[:4].astype(int) + 5, "clark": (both / both.iloc[0] * 100).round(1),
                         "allen": (a / a.iloc[0] * 100).round(1)})


def young():
    y = load_cited(__file__, "young")
    y["n"] = range(1, len(y) + 1)
    return y[["n", "first", "last"]]


if __name__ == "__main__":
    write_table(energy(), __file__, "energy")
    write_table(wages(), __file__, "wages")
    write_table(young(), __file__, "young")
