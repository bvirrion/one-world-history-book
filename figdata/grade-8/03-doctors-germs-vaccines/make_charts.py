"""Chapter 43 of Book 1: children dead before five in Sweden (Gapminder, derived table of the series)."""
from pathlib import Path

import pandas as pd
from cited import load_cited
from figout import write_table

ROOT = Path(__file__).resolve().parents[3]
VAR = "child_mortality_0_5_year_olds_dying_per_1000_born"


def sweden():
    d = pd.read_csv(ROOT / "data/derived/gapminder.csv")
    d = d[(d.iso3 == "SWE") & (d.variable == VAR) & (d.year.between(1800, 1913))]
    d = d.sort_values("year")
    return pd.DataFrame({"year": d.year.astype(int).values, "dead": (d.value / 10).round(1).values})


def boston():
    d = load_cited(__file__, "boston")
    d["rate"] = [round(100 * float(x) / float(n), 1) for x, n in zip(d.died, d.people)]
    d["y"] = [2, 1]
    return d[["y", "rate"]]


if __name__ == "__main__":
    write_table(sweden(), __file__, "sweden")
    write_table(boston(), __file__, "boston")
