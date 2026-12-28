from fractions import Fraction as F

from make_charts import poll, wheat


def test_wheat_adds_up():
    b = lambda q, bu=0, p=0: F(q) * 8 + F(bu) + F(p) / 4
    masters, seed, sold, left = b(F(59, 2)) + b(F(63, 2)), b(31, 2), b(21, 1), b(18, F(7, 2), F(1, 2))
    used = b(124, 7, 1)
    house = used - masters - seed - sold
    assert used + left == b(143, F(5, 2), F(3, 2))
    got = [float(x / 8) for x in (masters, seed, sold, left, house)]
    assert all(abs(a - g) < 0.06 for a, g in zip(wheat()["quarters"].astype(float), got))


def test_poll():
    p = dict(zip(poll()["row"].astype(int), poll()["percent"]))
    assert p[14] == 93 and p[1] == 35 and p[10] == 78
