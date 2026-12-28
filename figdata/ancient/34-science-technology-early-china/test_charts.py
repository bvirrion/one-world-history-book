import math

from make_charts import area, bounds


def test_circle_between_bounds():
    d = bounds()
    assert (d.lower < math.pi).all() and (d.upper > math.pi).all()


def test_liu_hui_printed_values():
    d = bounds().set_index("sides")
    assert abs(d.lower[192] - (3.14 + 64 / 62500)) < 2e-5
    assert abs(d.upper[192] - (3.14 + 169 / 62500)) < 3e-5
    assert abs(area(12) - 3) < 1e-9


def test_equal_supply():
    shares = [10000 / 8, 9500 / 10, 12350 / 13, 12200 / 20]
    assert shares == [1250, 950, 950, 610]
    assert [round(250000 * s / sum(shares)) for s in shares] == [83112, 63165, 63165, 40559]


def test_calendar():
    month = 29 + 43 / 81
    late = month - 29.53059
    assert 23 < late * 86400 < 24
    assert 294 < 1 / late * month / 365.25 < 296


def test_fangcheng():
    x, y, z = 9.25, 4.25, 2.75
    assert (3 * x + 2 * y + z, 2 * x + 3 * y + z, x + 2 * y + 3 * z) == (39, 34, 26)
