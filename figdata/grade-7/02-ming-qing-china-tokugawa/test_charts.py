from make_charts import table


def test_china_doubles_and_japan_stands_still():
    c = table("china")["million"].astype(float).tolist()
    j = table("japan")["million"].astype(float).tolist()
    assert 1.9 < c[-1] / c[0] < 2.1
    assert max(j) / min(j) < 1.1
