"""Chapter 1: calendar dates that fit the radiocarbon result of the Birmingham parchment (1456 +- 21 BP, IntCal20)."""
from pathlib import Path

import numpy as np
import pandas as pd
from figout import write_table

ROOT = Path(__file__).resolve().parents[3]
AGE, SIGMA = 1456, 21          # ledger med:birmingham-bp


def calibrate(age=AGE, sigma=SIGMA):
    c = pd.read_csv(ROOT / "data" / "derived" / "intcal20.csv")
    cal, c14, err = (c[k].to_numpy(float) for k in c.columns[:3])
    o = np.argsort(cal)
    years = np.arange(500, 801)                      # AD
    bp = 1950 - years
    m, s = np.interp(bp, cal[o], c14[o]), np.interp(bp, cal[o], err[o])
    p = np.exp(-0.5 * (age - m) ** 2 / (sigma ** 2 + s ** 2)) / np.sqrt(sigma ** 2 + s ** 2)
    return years, p / p.sum()


def hpd(years, p, level=0.954):
    o = np.argsort(p)[::-1]
    keep = o[: np.searchsorted(np.cumsum(p[o]), level) + 1]
    return int(years[keep].min()), int(years[keep].max())


if __name__ == "__main__":
    y, p = calibrate()
    print(hpd(y, p))
    k = (y >= 540) & (y <= 680)
    write_table(pd.DataFrame({"year": y[k], "percent": 100 * p[k]}), __file__, "birmingham")
