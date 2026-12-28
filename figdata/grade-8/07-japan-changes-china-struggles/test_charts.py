from make_charts import income


def test_japan_overtakes():
    j, c = income("JPN"), income("CHN")
    assert float(j[j.year == 1913].gdppc.iloc[0]) > 2 * float(c[c.year == 1913].gdppc.iloc[0])
