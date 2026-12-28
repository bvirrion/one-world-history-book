from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent / "out"


def test_exports_quoted():
    x = pd.read_csv(OUT / "exports.csv").set_index("year")
    assert [round(x[c][1913]) for c in ("GBR", "FRA", "USA")] == [26, 14, 6]
    j = pd.read_csv(OUT / "exports-jpn.csv").set_index("year").JPN
    assert round(j[1880]) == 4 and round(j[1913]) == 14


def test_gold_quoted():
    g = pd.read_csv(OUT / "gold.csv").set_index("year")
    assert g.t.min() == g.t[1883] and round(g.t[1883]) == 144 and round(g.t[1908]) == 670
    assert round(g.a[1908] / g.t[1908], 2) == 0.37


def test_prices_fall_then_rise():
    p = pd.read_csv(OUT / "prices.csv").set_index("year")
    q = p / p.loc[1873]
    assert [round(100 * (1 - q[c][1896])) for c in ("GBR", "USA", "DEU")] == [17, 30, 12]
    q = p / p.loc[1896]
    assert [round(100 * (q[c][1913] - 1)) for c in ("GBR", "USA", "DEU")] == [15, 18, 27]


def test_capital():
    c = pd.read_csv(OUT / "capital.csv").set_index("year")
    assert round(c.export.sum()) == 2333 and round(c.export.loc[1905:].sum()) == 1116
    assert c.export.idxmax() == 1912


def test_rates():
    r = pd.read_csv(OUT / "rates.csv").set_index("year")
    assert r.JPN[1870] > 7 and r.JPN[1913] < 5 and r.GBR[1896] < 2.1
