from make_charts import calories


def test_sum_and_share_of_bread():
    k = calories()["kcal"].astype(float).tolist()
    assert sum(k) == 1941
    assert round(100 * k[0] / sum(k)) == 63
