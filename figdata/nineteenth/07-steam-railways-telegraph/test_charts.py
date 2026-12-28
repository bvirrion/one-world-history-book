import pandas as pd
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_rail():
    us = pd.read_csv(OUT / "rail_us.csv").set_index("year").km
    gb = pd.read_csv(OUT / "rail_gb.csv").set_index("year").km
    assert abs(us[1900] - 320.2) < 0.1 and abs(gb[1840] - 2.39) < 0.001


def test_mania():
    assert pd.read_csv(OUT / "mania.csv").million.max() == 132
