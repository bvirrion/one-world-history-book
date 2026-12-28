import math

from make_charts import dies, silent


def test_gap():
    assert abs(silent(5, 15.35) - 0.1) < 0.001 and abs(silent(20, 3.84) - 0.1) < 0.001 and abs(silent(100, 0.77) - 0.1) < 0.002
    assert round(1 / (0.03 * 5), 1) == 6.7 and round(1 / (0.03 * 20), 1) == 1.7 and round(1 / (0.03 * 100) * 12) == 4


def test_magnesia():
    assert round(dies(243, 36)) == 42 and round(dies(887, 40)) == 42  # as Ellis-Evans' table 1, after Esty
    assert round(100 * (1 - 6 / 243), 1) == 97.5
    assert [round(42 * c * 16.71 / 1e6) for c in (10000, 20000, 40000)] == [7, 14, 28]


def test_wear():
    assert round((123.274 - 122.5) / 0.043) == 18
    loss = 123.274 - 121.9
    assert [round(loss / r) for r in (0.774 / 15, 0.043, 0.774 / 20)] == [27, 32, 36]  # exercise


def test_exercises():
    assert dies(120, 48) == 80 and 1 - 15 / 120 == 0.875
