import pandas as pd
from pathlib import Path

OUT = Path(__file__).parent / "out"


def test_order_of_income():
    v = {k: pd.read_csv(OUT / f"gdp_{k}.csv").set_index("year").gdppc for k in ("gbr", "bel", "deu", "fra", "usa", "jpn")}
    assert v["usa"][1913] > v["gbr"][1913] > v["bel"][1913] > v["deu"][1913] > v["fra"][1913] > v["jpn"][1913]
    assert v["gbr"][1870] > v["usa"][1870]


def test_coal():
    assert len(pd.read_csv(OUT / "coal_be.csv")) == 4 and pd.read_csv(OUT / "coal_de.csv").mt.iloc[-1] == 157.3


def test_shares_below_whole():
    s = pd.read_csv(OUT / "shares.csv")
    assert s.y1870.sum() < 100 and s.y1913.sum() < 100
