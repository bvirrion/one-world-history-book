from make_charts import AGE, ERR, curve, cyprus, span


def test_plateau_is_three_centuries_wide():
    assert span(AGE, ERR) == (-745, -421)


def test_steep_part_is_narrow():
    assert span(2650, 30) == (-813, -800)


def test_cyprus_parts():
    d = cyprus()
    assert list(d.other) == [8, 3, 2]
    assert (d[["blades", "weapons", "tools", "ornaments", "other"]].sum(axis=1) == d.total).all()


def test_curve_ends():
    assert curve().year.min() == -1000
