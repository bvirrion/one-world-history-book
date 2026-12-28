import make_charts as c


def test_exports():
    d = c.exports().set_index("year")
    assert abs(d.sugar[1789] - 141000000 * 0.48951 / 1e6) < 0.01
    assert abs(d.coffee[1789] - 37.61) < 0.01 and abs(d.coffee[1801] - 21.25) < 0.01
    assert d.sugar[1826] < 0.05
