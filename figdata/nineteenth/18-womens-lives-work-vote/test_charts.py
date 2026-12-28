from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent / "out"


def test_jobs():
    j = pd.read_csv(OUT / "jobs.csv")
    assert j.thousands.is_monotonic_increasing and j.thousands.iloc[-1] == 1664


def test_births():
    f, g, u = (pd.read_csv(OUT / f"births-{k}.csv").set_index("year")["value"] for k in ("fra", "gbr", "usa"))
    assert f[1848] < 3.6 and g[1848] > 4.5
    assert u[1800] > 7 and u[1914] < 3.6
    assert f[1914] < g[1914] < u[1914]


def test_map():
    assert (OUT / "vote.tex").stat().st_size > 1000


def test_turnout():
    t = pd.read_csv(OUT / "turnout.csv").set_index("year")
    assert t.women[1893] > t.men[1893]
    assert ((t.men - t.women)[1:] < 5).all()
