from make_charts import area


def test_area():
    a = area()
    assert abs(sum(a["last"]) - 27.0) < 0.2
    assert sum(a["first"]) < 1.5
