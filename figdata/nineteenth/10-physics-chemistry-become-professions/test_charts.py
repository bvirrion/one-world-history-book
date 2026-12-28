import pandas as pd
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_joule():
    j = pd.read_csv(OUT / "joule.csv").set_index("year")
    assert abs(j.now.iloc[0] - 778.2) < 0.1
    assert abs(j.ftlb[1849] / j.now[1849] - 1) < 0.01 < abs(j.ftlb[1845] / j.now[1845] - 1)


def test_nobel_total():
    assert pd.read_csv(OUT / "nobel.csv").n.sum() == 33
