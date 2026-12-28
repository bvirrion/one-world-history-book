import make_charts as c


def test_exports():
    d = c.exports().set_index("year")
    assert abs(d.sugar[1789] - 141 * 0.48951) < 0.2 and d.sugar[1826] < 0.05
    assert d.coffee[1826] > 0.4 * d.coffee[1789] * 0.99


def test_income():
    for iso in ("MEX", "PER", "CHL"):
        d = c.income(iso)
        assert d.year.min() == 1800 and d.year.max() == 1870 and d.gdppc.between(300, 4000).all()
