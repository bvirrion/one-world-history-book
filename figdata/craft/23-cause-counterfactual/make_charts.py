"""Charts of chapter 23: cholera deaths in south London in 1849 and 1854; the chance that every crisis passes."""
import pandas as pd

from cited import load_cited
from econdata import maddison
from figout import write_table

RISK = 0.2


def cholera():
    d = load_cited(__file__, "cholera").drop(columns=["ledger"], errors="ignore")
    d["x"] = [1.0, 2.0]
    return d


def expected():
    """Deaths of 1854 in the mixed districts, had they moved like the districts of the Southwark and Vauxhall."""
    d = cholera()
    return d["y1849"][1] * d["y1854"][0] / d["y1849"][0]


def quiet(n=10, risk=RISK):
    return pd.DataFrame({"n": range(1, n + 1), "p": [round(100 * (1 - risk) ** k) for k in range(1, n + 1)]})


def product():
    d = maddison(["USA"], since=1870).set_index("year")
    return (d["gdppc"] * d["pop"] / 1e6).round(1)


if __name__ == "__main__":
    write_table(cholera(), __file__, "cholera")
    write_table(pd.DataFrame({"x": [2.0], "y": [round(expected())]}), __file__, "expected")
    write_table(quiet(), __file__, "quiet")
