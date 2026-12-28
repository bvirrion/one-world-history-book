from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent


def test_snow_rates():
    s = pd.read_csv(HERE / "out" / "snow.csv")
    # Snow printed 315, 37 and 59; his 98 deaths in 26,107 houses make 37.5, and 1,422 in 256,423 make 55
    assert s.rate.iloc[0] == 315
    assert s.rate.iloc[1] in (37, 38)


def test_life_expectancy_quoted_in_the_text():
    p = pd.read_csv(HERE / "out" / "lex.csv").set_index("year")
    assert (p.SWE[1800], p.SWE[1850], p.SWE[1900], p.SWE[1910]) == (32.2, 44.7, 52.3, 57.8)
    assert (p.FRA[1871], p.FRA[1910]) == (29.6, 51.7) or (p.FRA[1871], p.FRA[1910]) == (29.7, 51.7)
    assert p.GBR[1910] == 54.0
