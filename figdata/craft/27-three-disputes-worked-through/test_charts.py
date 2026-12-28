from make_charts import rate, returns, saving


def test_allen():
    d = returns()
    mid = d[(d["output"] == 3) & (d["part"] == 40)].iloc[0]
    assert mid["england"] == 38.0 and mid["france"] == 2.5
    assert d["england"].min() == 12.3 and d["england"].max() == 59.2
    assert d["france"].max() == 15.3 and (d["france"] < 0).sum() == 4
    assert (d["england"] > d["france"]).all()


def test_steps():
    assert round(saving(840, 6.25), 1) == 332.7 and round(saving(2800, 9)) == 320
    assert round(100 * saving(840, 6.25) / 840) == 40 and round(100 * saving(2800, 9) / 2800) == 11
    assert round(840 / 6.25) == 134 and round(2800 / 9) == 311


def test_lower_wage():
    assert round(rate(840, 3.75)) == 15
