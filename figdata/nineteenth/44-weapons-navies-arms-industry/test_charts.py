from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent / "out"


def test_navy():
    n = pd.read_csv(OUT / "navy.csv").set_index("year")
    assert (n.britain > n.germany).all()
    assert n.germany[1912] / n.germany[1903] > 2
    assert n.britain[1907] == n.britain.min()


def test_burden():
    b = pd.read_csv(OUT / "burden.csv")
    assert b.burden.is_monotonic_increasing and b.burden.max() < 5


def test_map():
    assert (OUT / "works.tex").stat().st_size > 1000
