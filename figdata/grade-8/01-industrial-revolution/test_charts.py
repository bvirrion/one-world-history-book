from make_charts import wages, yarn


def test_yarn():
    d = yarn()
    assert float(d["shillings"].iloc[0]) == 38
    assert abs(float(d["shillings"].iloc[-1]) - 2.9167) < 0.001
    assert 12 < 38 / float(d["shillings"].iloc[-1]) < 14


def test_wages():
    d = wages()
    assert d["clark_i"].iloc[0] == 100 and d["allen_i"].iloc[0] == 100
    assert d["clark_i"].iloc[-1] > 150 and d["allen_i"].iloc[-1] > 150
