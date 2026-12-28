from make_charts import boyle


def test_product_nearly_constant():
    t = boyle()
    p = t.space * t.pressure
    assert len(t) == 25
    # 48 x 29 1/8 = 1398; all products stay within 1.4 per cent of one another
    assert p.iloc[0] == 1398.0 and p.max() / p.min() < 1.014
