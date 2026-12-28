"""Chapter 6: how long after its latest coin was a hoard buried? Calculations, no data.
Model: new coins make up a share k of the money in use each year, and the hoard is a fair sample of n coins of it. The chance
that none of the n is younger than t years is exp(-k n t)."""
import math

import pandas as pd

from figout import write_table

K = 0.03


def silent(n, t, k=K):
    """Probability that a hoard of n coins, buried t years after a given day, holds no coin struck after that day."""
    return math.exp(-k * n * t)


def dies(n, d):
    """Estimated number of dies from n coins showing d dies, if some dies struck many coins and others few."""
    return n * d / (n - d)


if __name__ == "__main__":
    t = [i / 4 for i in range(0, 61)]
    write_table(pd.DataFrame({"years": t, "n5": [silent(5, x) for x in t], "n20": [silent(20, x) for x in t],
                              "n100": [silent(100, x) for x in t]}), __file__, "gap")
