from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent / "out"


def test_illiteracy_falls():
    for n in ("us-other", "us-white", "italy"):
        d = pd.read_csv(OUT / f"{n}.csv")
        assert d.pct.is_monotonic_decreasing
    assert pd.read_csv(OUT / "italy.csv").pct.iloc[-1] == 56


def test_staff():
    s = pd.read_csv(OUT / "staff.csv")
    assert (s.y1907 > s.y1895).all()
    assert round(s.y1907.iloc[1] / s.y1895.iloc[1], 1) == 1.7


def test_map():
    assert (OUT / "places.tex").stat().st_size > 1000


def test_religions():
    r = pd.read_csv(OUT / "religions.csv")
    assert abs(r.millions.sum() - 1608.1) < 0.2
    assert r.millions.iloc[0] == 11.2 and r.millions.iloc[-1] == 272.6
