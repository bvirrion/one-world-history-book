"""Table of Book 9, chapter 14: what choosing does to a mean and to its error (invented measurements)."""
import numpy as np
import pandas as pd
from figout import write_table

N, KEEP = 140, 58          # sizes as in Millikan's notebooks and paper; the values are invented
TRUE, EXPECTED, SPREAD = 100.0, 102.0, 3.0


def sample(seed=14):
    x = np.random.default_rng(seed).normal(TRUE, SPREAD, N)
    kept = np.zeros(N, bool)
    kept[np.argsort(abs(x - EXPECTED))[:KEEP]] = True
    return x, kept


def summary(x):
    return x.mean(), x.std(ddof=1), x.std(ddof=1) / len(x) ** 0.5


if __name__ == "__main__":
    x, kept = sample()
    d = pd.DataFrame({"n": np.arange(1, N + 1), "value": x.round(2)})
    write_table(d[kept], __file__, "kept")
    write_table(d[~kept], __file__, "left_out")
    print("all", [round(v, 2) for v in summary(x)], "kept", [round(v, 2) for v in summary(x[kept])])
