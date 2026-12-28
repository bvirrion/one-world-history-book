from make_charts import dividends


def test_sums():
    t = dividends()
    total = t.spices + t.cash + t.bonds
    assert total.iloc[0] == 162.5
    # ninety years, about 19 per cent a year
    assert 19 < total.sum() / 90 < 20
    assert (t.spices[4:] == 0).all()
