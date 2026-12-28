"""Numbers printed in chapter 24."""
from make_charts import counts, infant, rates


def test_counts():
    c = counts().set_index("year")
    assert (c.sum(axis=1) == 19).all()
    assert c.loc[1977].tolist() == [3, 0, 16]


def test_infant():
    i = infant().set_index("year").round(0)
    assert i.loc[1960, ["CUB", "CRI", "CHL", "MEX", "BRA"]].astype(int).tolist() == [37, 71, 124, 106, 127]
    assert i.loc[1990, ["CUB", "CRI", "CHL", "MEX", "BRA"]].astype(int).tolist() == [11, 14, 16, 38, 52]


def test_rates():
    assert rates().rate.round(1).tolist() == [412.0, 34.1, 30.9, 0.5]
