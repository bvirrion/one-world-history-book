from make_charts import boston, sweden


def test_sweden():
    d = sweden().set_index("year").dead
    assert len(d) == 114
    assert d[1800] > 35 and d[1910] < 12


def test_boston():
    assert list(boston()["rate"]) == [14.7, 2.1]
