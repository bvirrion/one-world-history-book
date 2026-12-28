from make_charts import flags


def test_sum():
    t = flags()
    assert abs(t.million.sum() - 12.521) < 0.003
    assert 0.46 < t.million.max() / t.million.sum() < 0.475
