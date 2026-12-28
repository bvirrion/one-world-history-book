from make_charts import assignat


def test_months_and_fall():
    d = assignat()
    assert len(d) == 57
    assert d["t"].is_monotonic_increasing
    assert float(d["value"].iloc[0]) > 90 and float(d["value"].iloc[-1]) < 5
