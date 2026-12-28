from make_charts import orders


def test_order():
    t = orders()
    assert list(t.copies) == sorted(t.copies, reverse=True)
    assert t.copies.iloc[0] == 2036 and len(t) == 10
