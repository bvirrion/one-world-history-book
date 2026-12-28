from make_charts import janissaries


def test_growth():
    d = janissaries().set_index("row")["men"].astype(float)
    assert 1.6 < d[2] / d[1] < 1.8
    assert 3.9 < d[3] / d[2] < 4.0
