from math import acos, cos, radians, sin

from make_charts import irrigation, population

UNITS = (144000, 7200, 360, 20, 1)


def days(*n):
    return sum(a * b for a, b in zip(n, UNITS))


def gregorian(jd):
    a = jd + 32044
    b = (4 * a + 3) // 146097
    c = a - 146097 * b // 4
    d = (4 * c + 3) // 1461
    e = c - 1461 * d // 4
    m = (5 * e + 2) // 153
    return 100 * b + d - 4800 + m // 10, m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1


def test_long_count():
    n = days(8, 17, 1, 4, 12)
    assert n == 1274852
    assert gregorian(584283) == (-3113, 8, 11)            # 3114 BC
    assert gregorian(584283 + n) == (378, 1, 14)
    assert gregorian(584285 + n) == (378, 1, 16)


def test_exercise_dates():
    assert days(9, 7, 0, 0, 0) == 1346400 and gregorian(584283 + 1346400)[0] == 573
    assert days(9, 0, 3, 9, 18) == 1297278 and gregorian(584283 + 1297278)[0] == 439
    assert days(9, 0, 3, 9, 18) - days(8, 17, 1, 4, 12) == 22426


def test_households():
    assert [round(2300 * h * p) for h, p in ((3, 5.5), (4, 7.4), (5, 9.7))] == [37950, 68080, 111550]


def test_distance():
    x, y, u, v = map(radians, (-98.84, 19.69, -89.62, 17.22))
    assert 990 < 6371 * acos(sin(y) * sin(v) + cos(y) * cos(v) * cos(x - u)) < 1030


def test_tables():
    assert list(population().low) == [75000, 85000, 57000]
    assert irrigation().ha.is_monotonic_increasing
