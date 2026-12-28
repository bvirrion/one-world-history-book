from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent / "out"


def test_prices_quoted():
    k = pd.read_csv(OUT / "uk.csv").set_index("year").p
    u = pd.read_csv(OUT / "us.csv").set_index("year").p
    assert len(k) == 31 and len(u) == 31
    assert k.idxmax() == 1877 and k.idxmin() == 1894
    assert round(k.loc[1875:1879].mean() - u.loc[1875:1879].mean()) == 11
    assert round(k.loc[1893:1897].mean() - u.loc[1893:1897].mean()) == 3


def test_ireland():
    p = pd.read_csv(OUT / "irishpop.csv").set_index("year").m
    assert p.is_monotonic_decreasing is False and p.idxmax() == 1841
    assert p[1851] == 6.55 and p[1901] == 4.46 and 4.6 < p[1891] < 4.8
    assert round(p[1901] / p[1841], 2) == 0.55
