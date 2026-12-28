from make_charts import table


def test_growth():
    j = table("japan").set_index("year").million
    assert 1.83 < j[1721] / j[1600] < 1.85
    assert j[1804] < j[1721]
    r = table("registers").set_index("year").million
    assert 1.43 < r[1795] / r[1764] < 1.45
