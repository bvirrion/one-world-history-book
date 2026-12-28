"""Charts of chapter 19: two estimates of China's income per head with reliability margins; rival series of Soviet growth."""
import pandas as pd
from cited import load_cited
from figout import write_table

# Grades given by Broadberry, Guan and Li for GDP per head: Northern Song and Ming B (up to 15 per cent), Qing A (up to 5).
GRADE_B, GRADE_A, QING = 0.15, 0.05, 1644


def bgl():
    d = load_cited(__file__, "bgl")
    y, v = d["year"].astype(int), d["gdp"].astype(float)
    d["half"] = [round(g * (GRADE_A if t >= QING else GRADE_B), 1) for t, g in zip(y, v)]
    return d[["year", "gdp", "half"]]


def maddison():
    return load_cited(__file__, "maddison")[["year", "gdp"]]


def soviet():
    d = load_cited(__file__, "soviet")
    d["row"] = range(len(d))
    return d[["row", "official", "khanin", "cia"]]


def walk():
    """Invented: an income of 10000 today, walked back at three rates."""
    rows = [(t, *(round(10000 / (1 + r) ** t, 1) for r in (0.0075, 0.01, 0.0125))) for t in range(0, 201, 5)]
    return pd.DataFrame(rows, columns=["ago", "low", "mid", "high"])


def compounded(column):
    """Times the income of 1960 reached in 1985, five years at each rate."""
    p = 1.0
    for g in soviet()[column].astype(float):
        p *= (1 + g / 100) ** 5
    return p


if __name__ == "__main__":
    write_table(bgl(), __file__, "bgl")
    write_table(maddison(), __file__, "maddison")
    write_table(walk(), __file__, "walk")
    write_table(soviet(), __file__, "soviet")
