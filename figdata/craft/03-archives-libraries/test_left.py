from make_charts import curve, left, sacks


def test_values():
    assert round(left(1300)) == 15 and round(left(1649)) == 30 and round(left(1650)) == 99
    assert round(left(1889)) == 160 and round(left(1890)) == 802
    assert curve().left.between(0, 1000).all()


def test_sacks():
    per, rest = sacks()
    assert round(per, -1) == 2830 and round(rest / 1e6) == 44
