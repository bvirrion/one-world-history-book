from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent


def test_seven_match_mendels_printed_ratios():
    s = pd.read_csv(HERE / "out" / "seven.csv")
    assert list(s.ratio) == [2.96, 3.01, 3.15, 2.95, 2.82, 3.14, 2.84]


def test_ten_plants_scatter_more_than_the_seven_experiments():
    t = pd.read_csv(HERE / "out" / "ten.csv").ratio
    s = pd.read_csv(HERE / "out" / "seven.csv").ratio
    assert (t.min(), t.max()) == (1.9, 4.67)
    assert t.max() - t.min() > 8 * (s.max() - s.min())


def test_figures_printed_in_the_text():
    s = pd.read_csv(HERE / "src" / "seven.csv")
    n = s.dominant + s.recessive
    chi = ((s.recessive - n / 4) ** 2 / (n * 3 / 16)).sum()
    assert 2 < chi < 2.3          # seven experiments: 7 would be the ordinary value
    assert round(8023 / 4) == 2006 and round((8023 * 3 / 16) ** 0.5) == 39
    t = pd.read_csv(HERE / "src" / "ten.csv")
    assert (t["round"].sum(), t.angular.sum()) == (336, 101)
