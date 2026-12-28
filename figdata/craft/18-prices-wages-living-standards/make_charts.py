"""Charts of chapter 18: labourers' wages in silver and in baskets, London = 100; invented recruits with a minimum height."""
from math import erf, exp, pi, sqrt

import pandas as pd
from cited import load_cited
from figout import write_table

MEAN, SD, MINIMUM = 165.0, 6.5, 162


def labour():
    d = load_cited(__file__, "labour")
    d["row"] = range(len(d), 0, -1)
    for c in ("silver", "ratio"):
        v = d[c].astype(float)
        d[c + "100"] = (100 * v / v.iloc[0]).round(0)
    return d[["row", "silver100", "ratio100"]]


def below(x):
    return 0.5 * (1 + erf((x - MEAN) / SD / sqrt(2)))


def recruits():
    """Invented: 1000 men, normal distribution, one bar for each centimetre [h, h+1)."""
    rows = [(h + 0.5, round(1000 * (below(h + 1) - below(h)), 1)) for h in range(146, 185)]
    d = pd.DataFrame(rows, columns=["height", "men"])
    d["refused"] = d["men"].where(d["height"] < MINIMUM, 0)
    d["taken"] = d["men"].where(d["height"] > MINIMUM, 0)
    return d[["height", "refused", "taken"]]


def mean_taken(minimum=MINIMUM, mean=MEAN):
    z = (minimum - mean) / SD
    return mean + SD * exp(-z * z / 2) / sqrt(2 * pi) / (1 - 0.5 * (1 + erf(z / sqrt(2))))


if __name__ == "__main__":
    write_table(labour(), __file__, "labour")
    write_table(recruits(), __file__, "recruits")
