"""Chapter 34: Liu Hui's method, computed: area of the inscribed polygon with 2n sides (circle of radius 1) and the outer bound he builds from it."""
import math

import pandas as pd
from figout import write_table


def area(n):
    """Area of the regular polygon with n sides in a circle of radius 1."""
    return n / 2 * math.sin(2 * math.pi / n)


def bounds():
    rows = []
    for k, n in enumerate((12, 24, 48, 96, 192), 1):
        inner, before = area(n), area(n // 2)
        rows.append((k, n, inner, 2 * inner - before))
    return pd.DataFrame(rows, columns=["pos", "sides", "lower", "upper"])


if __name__ == "__main__":
    write_table(bounds().round(5), __file__, "bounds")
