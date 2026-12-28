from math import acos, cos, radians, sin

from make_charts import stages


def km(a, b):
    (x, y), (u, v) = [(radians(p), radians(q)) for p, q in (a, b)]
    return 6371 * acos(sin(y) * sin(v) + cos(y) * cos(v) * cos(x - u))


def test_order():
    d = stages()
    assert list(d.start) == sorted(d.start) and (d.span > 0).all()


def test_before_present():
    assert 5000 - 1950 == 3050 and 3400 - 1950 == 1450 and 2838 - 1950 == 888
    assert 3110 - 1950 == 1160 and 2740 - 1950 == 790 and 2680 - 1950 == 730 and 2340 - 1950 == 390


def test_distance_bismarck_tonga():
    assert 4000 < km((150.5, -5), (184.8, -21.1)) < 4200
    assert 700 < km((178.5, -18.1), (184.8, -21.1)) < 780


def test_census():
    assert 746237 + 166013 + 69485 == 981735
    assert round(746237 / 92440, 1) == 8.1
