from make_charts import budget


def test_always_spends_more():
    d = budget()
    gap = (d["spent"].astype(float) - d["received"].astype(float)).tolist()
    assert gap == [16, 138, 143, 45]
