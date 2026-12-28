from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent / "out"


def test_provinces():
    d = pd.read_csv(OUT / "provinces.csv").set_index("province")
    assert abs(d.loc["Punjab", "muslim"] / d.loc["Punjab"].sum() - 0.57) < 0.005
    assert abs(d.loc["Bengal", "muslim"] / d.loc["Bengal"].sum() - 0.55) < 0.005


def test_evacuation_totals():
    d = pd.read_csv(OUT / "evacuation.csv")
    assert abs(d.east.sum() - 2.213334) < 1e-3 and abs(d.west.sum() - 3.544575) < 1e-3
