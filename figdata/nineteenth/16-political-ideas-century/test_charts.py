from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent / "out"


def test_reichstag():
    r = pd.read_csv(OUT / "reichstag.csv").set_index("year")
    assert len(r) == 13 and r.socdem[1871] == 3.2 and r.socdem[1912] == 34.8
    assert (r.sum(axis=1) < 100).all()
    assert r.socdem.idxmax() == 1912 and r.loc[1890, "socdem"] == r.loc[1890].max()
    assert round(r.natlib[1871] + r.leftlib[1871]) == 39 and round(r.natlib[1912] + r.leftlib[1912]) == 26


def test_map():
    assert (OUT / "vote.tex").stat().st_size > 1000
