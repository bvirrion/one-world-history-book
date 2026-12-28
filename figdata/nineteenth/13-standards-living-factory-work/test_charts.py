from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent


def test_two_series_disagree_about_when():
    w = pd.read_csv(HERE / "out" / "wages.csv").set_index("mid")
    # Clark: below the 1770s until after 1800; Allen: already above it in the 1790s, then flat until the 1820s
    assert w.clark_i[1805] < 100 < w.allen_i[1795]
    assert abs(w.allen_i[1825] - w.allen_i[1795]) < 1
    assert 60 <= w.clark_i[1865] - 100 <= 66
    assert 56 <= w.allen_i[1865] - 100 <= 57


def test_real_wages_quoted_in_the_text():
    p = pd.read_csv(HERE / "out" / "after.csv").set_index("year")
    assert [round(p[c][1913]) for c in ("GBR", "DEU", "FRA", "USA", "SWE")] == [149, 196, 132, 183, 238]
