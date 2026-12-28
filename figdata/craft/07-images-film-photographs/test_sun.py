import math
from datetime import date, timedelta

from make_charts import BERLIN, PETROGRAD, REICHSTAG, STORMING, declination, height, shadow


def test_declination():
    assert abs(declination(date(2000, 6, 21)) - 23.44) < 0.02 and abs(declination(date(1917, 3, 21))) < 0.3
    assert round(declination(STORMING), 1) == -16.2


def test_noon():
    a, b = height(PETROGRAD, STORMING, 12), height(BERLIN, REICHSTAG, 12)
    assert round(a, 1) == 13.9 and round(1.70 * shadow(a), 1) == 6.9 and round(b) == 53 and round(3 * shadow(b), 1) == 2.3


def test_daylight():
    up = [h / 60 for h in range(1440) if height(PETROGRAD, STORMING, h / 60) > 0]
    assert 8 <= up[0] < 8.3 and 15.7 < up[-1] <= 16


def test_exercise():
    # a post of 3 m with a shadow of 6 m, Berlin, 2 May
    h = math.degrees(math.atan(3 / 6))
    assert round(h, 1) == 26.6
    am = [t / 60 for t in range(240, 720) if height(BERLIN, REICHSTAG, t / 60) >= h][0]
    assert 7.4 < am < 7.8  # and as long before noon as after
    assert round(shadow(30), 2) == 1.73
    # days of the year on which the noon sun passes this height in Berlin
    noon = [height(BERLIN, date(1945, 1, 1) + timedelta(k), 12) for k in range(365)]
    days = [date(1945, 1, 1) + timedelta(k) for k in range(364) if (noon[k] - h) * (noon[k + 1] - h) <= 0]
    assert days == [date(1945, 2, 20), date(1945, 10, 21)]
