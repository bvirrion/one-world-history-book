import pandas as pd
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_steel_order():
    s = pd.read_csv(OUT / "steel.csv").set_index("year")
    assert s.gb[1880] > s.us[1880] > s.de[1880]
    assert s.us[1907] > s.de[1907] > s.gb[1907]
    assert abs(s.us[1907] - 23.74) < 0.01


def test_rails_and_oil():
    r = pd.read_csv(OUT / "rails.csv").set_index("year").usd
    assert r[1898] == r.min() and r[1868] == r.max()
    assert pd.read_csv(OUT / "oil.csv").mbarrels.is_monotonic_increasing
