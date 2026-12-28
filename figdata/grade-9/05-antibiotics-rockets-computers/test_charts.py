from make_charts import chips


def test_chips():
    d = chips()
    assert list(d.year) == sorted(d.year) and (d.parts.diff().dropna() > 0).all()
    assert d.parts.iloc[0] == 64 and d.parts.iloc[-1] == 10**6
