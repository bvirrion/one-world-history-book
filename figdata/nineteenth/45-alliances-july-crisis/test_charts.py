from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent / "out"


def test_armies():
    a = pd.read_csv(OUT / "armies.csv")
    assert (a.mobilised > 2 * a.peace).all()
    assert a.mobilised.is_monotonic_increasing


def test_map():
    assert (OUT / "europe-1914.tex").stat().st_size > 1000
