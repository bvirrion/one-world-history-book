from make_charts import SE, covered, rule, waves


def test_rule():
    assert abs(float(rule(271)) - 15.06) < 0.01
    assert 0.5 < SE < 0.6


def test_covered():
    assert covered(0) == (27, 150)
    assert 60 <= covered(6)[0] <= 62


def test_smoothing_shrinks():
    w = waves().dropna()
    assert w["mean"].std() < 0.35 * w["value"].std()
