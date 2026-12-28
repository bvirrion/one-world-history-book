from make_charts import table


def test_peak_is_in_1641_and_the_fall_comes_after_1686():
    c = table().set_index("year")["thousand"]
    assert c.idxmax() == 1641
    assert c[1704] < c[1686] / 3
    assert c[1770] < c[1600]
