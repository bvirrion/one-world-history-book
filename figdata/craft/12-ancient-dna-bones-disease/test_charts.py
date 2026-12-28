import pandas as pd
from make_charts import altheim, hair_steps


def test_hair_adds_up_to_23_cm():
    h = hair_steps(pd.DataFrame({"length": [4.0, 4, 5, 10], "ratio": [0.71229, 0.71028, 0.71086, 0.71255]}))
    assert h.cm.max() == 23 and len(h) == 8 and h.ratio.iloc[0] == 712.29


def test_altheim_errors():
    a = altheim(pd.DataFrame({"year": [470.0], "share": [35.0], "low": [21.0], "high": [50.0]}))
    assert a.minus[0] == 14 and a.plus[0] == 15
