"""Life expectancy in five countries; two causes of death in the United States; the effect of the sulfa drugs."""
import pandas as pd
from cited import load_cited
from econdata import gapminder
from figout import write_table

COUNTRIES = ["GBR", "USA", "IND", "EGY", "BRA"]


def life():
    d = gapminder("lex", COUNTRIES, since=1910)
    return d.pivot(index="year", columns="iso3", values="value").reset_index()[["year"] + COUNTRIES]


def series(name):
    """Years whose figure cannot be read with certainty on the scan (tuberculosis 1937, 1940, 1941, 1943-45, 1947-49) are left out of src/."""
    d = load_cited(__file__, name).drop(columns="ledger")
    return pd.DataFrame({"year": d.year.astype(int), "rate": d.rate.astype(float)})


def sulfa():
    d = load_cited(__file__, "sulfa")
    lo, hi = d.low.astype(float), d.high.astype(float)
    return pd.DataFrame({"y": [4, 3, 2, 1], "low": lo, "width": hi - lo})


def penicillin():
    d = load_cited(__file__, "penicillin")
    return pd.DataFrame({"year": d.year.astype(int), "units": d.units.astype(float)})


if __name__ == "__main__":
    write_table(life(), __file__, "life")
    write_table(series("tuberculosis"), __file__, "tuberculosis")
    write_table(series("maternal"), __file__, "maternal")
    write_table(sulfa(), __file__, "sulfa")
    write_table(penicillin(), __file__, "penicillin")
