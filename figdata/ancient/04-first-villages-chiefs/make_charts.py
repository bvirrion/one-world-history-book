"""Skulls with wounds, healed or not, in Neolithic graves of six regions; 95 % range for the size of each sample."""
import math

import pandas as pd
from cited import load_cited
from figout import write_table


def wilson(p, n, z=1.96):
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return c - h, c + h


def trauma():
    d = load_cited(__file__, "trauma")
    d["percent"], d["n"] = pd.to_numeric(d.percent), pd.to_numeric(d.n)
    ends = [wilson(p / 100, n) for p, n in zip(d.percent, d.n)]
    d["minus"] = [p - 100 * a for p, (a, _) in zip(d.percent, ends)]
    d["plus"] = [100 * b - p for p, (_, b) in zip(d.percent, ends)]
    d["row"] = range(len(d), 0, -1)
    return d[["region", "percent", "n", "minus", "plus", "row"]].round(2)


if __name__ == "__main__":
    write_table(trauma(), __file__, "trauma")
