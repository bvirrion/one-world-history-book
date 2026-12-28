import pandas as pd
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_energy_totals():
    e = pd.read_csv(OUT / "energy.csv")
    totals = [19.167, 16.925, 20.253, 29.602, 35.089, 52.347, 96.462]
    assert (abs(e[["muscle", "wood", "windwater", "coal"]].sum(axis=1) - totals) < 0.005).all()


def test_yarn_falls():
    y = pd.read_csv(OUT / "yarn.csv")
    assert y.shillings.iloc[0] == 38 and abs(y.shillings.iloc[-1] - 35 / 12) < 0.001 and len(y) == 24


def test_gdp():
    g = pd.read_csv(OUT / "gdp_gbr.csv").set_index("year").gdppc
    assert round(g[1800]) == 3343 and round(g[1850]) == 4332
