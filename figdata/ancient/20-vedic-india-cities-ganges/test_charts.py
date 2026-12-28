from make_charts import walls


def test_circuits_in_km():
    assert list(walls()["km"]) == [7.0, 5.9, 5.3, 4.3, 1.4]
