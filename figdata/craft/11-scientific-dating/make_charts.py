"""Tables of Book 9, chapter 11: pieces of IntCal20, and dates calibrated against it."""
from pathlib import Path

import numpy as np
import pandas as pd
from figout import write_table

ROOT = Path(__file__).resolve().parents[3]


def curve(bp):
    """Radiocarbon age and its standard error for calendar years before 1950."""
    c = pd.read_csv(ROOT / "data" / "derived" / "intcal20.csv").sort_values("cal_bp")
    return (np.interp(bp, c.cal_bp, c.c14_age), np.interp(bp, c.cal_bp, c.c14_sigma))


def bc(y):
    return np.asarray(y, float) + 1949


def ad(y):
    return 1950 - np.asarray(y, float)


def calibrate(age, sigma, bp):
    m, s = curve(bp)
    v = sigma ** 2 + s ** 2
    p = np.exp(-0.5 * (age - m) ** 2 / v) / np.sqrt(v)
    return p / p.sum()


def ranges(years, p, level=0.954):
    """Shortest set of years that holds `level` of the probability, as (first, last, share)."""
    o = np.argsort(p)[::-1]
    keep = np.zeros(len(p), bool)
    keep[o[: np.searchsorted(np.cumsum(p[o]), level) + 1]] = True
    out, start = [], None
    for i, k in enumerate(keep):
        if k and start is None:
            start = i
        if k and (i == len(keep) - 1 or not keep[i + 1]):
            out.append((int(years[start]), int(years[i]), float(p[start:i + 1].sum())))
            start = None
    return out


def main():
    y = np.arange(1720, 1479, -5)
    m, s = curve(bc(y))
    write_table(pd.DataFrame({"bc": y, "age": m, "lo": m - 2 * s, "hi": m + 2 * s}), __file__, "plateau")
    yy = np.arange(1900, 1300, -1)
    p = calibrate(3310, 35, bc(yy))
    k = (yy <= 1720) & (yy >= 1480)
    write_table(pd.DataFrame({"bc": yy[k], "percent": 100 * p[k]}), __file__, "thera")
    y = np.arange(970, 1041)
    m, s = curve(ad(y))
    write_table(pd.DataFrame({"ad": y, "age": m, "lo": m - 2 * s, "hi": m + 2 * s}), __file__, "spike")


if __name__ == "__main__":
    main()
    for a, s_, f, yy in ((1456, 21, ad, np.arange(400, 901)), (3310, 35, bc, np.arange(1900, 1300, -1)),
                         (1030, 25, ad, np.arange(800, 1250)), (1281, 27, ad, np.arange(500, 1100)),
                         (1220, 48, ad, np.arange(500, 1150)), (2450, 30, bc, np.arange(1000, 200, -1))):
        pr = calibrate(a, s_, f(yy))
        print(a, s_, [(b, c, round(100 * d)) for b, c, d in ranges(yy, pr)], [(b, c, round(100 * d)) for b, c, d in ranges(yy, pr, .683)])
    print([(y, round(float(curve(ad(y))[0]))) for y in range(550, 681, 10)])
    print([(y, round(float(curve(bc(y))[0]))) for y in range(1690, 1489, -10)])
