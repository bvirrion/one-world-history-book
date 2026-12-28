from math import acos, pi, sqrt

from make_charts import APRIL, bars, day_number, islamic, sexagenary, weekday
from sky import moon_eclipse


def test_calendars():
    assert day_number(2000, 1, 1) == 2451558 and weekday(1066, 10, 14) == "Saturday"  # Hastings, a Saturday
    assert (sexagenary(1066, 4, 2), sexagenary(1066, 4, 24), sexagenary(1066, 4, 25)) == ("jiwei", "xinsi", "renwu")
    assert islamic(458, 5, 10) == day_number(1066, 4, 9) and islamic(458, 5, 24) == day_number(1066, 4, 23)
    assert weekday(1066, 4, 23) == "Sunday" and weekday(1066, 4, 25) == "Tuesday"
    assert 2 + 66 == day_number(1066, 6, 7) - APRIL
    assert islamic(448, 6, 15) == day_number(1056, 8, 30)
    assert islamic(656, 1, 1) == day_number(1258, 1, 8) and islamic(656, 2, 14) == day_number(1258, 2, 20) and weekday(1258, 2, 20) == "Wednesday"


def test_table():
    b = bars()
    assert list(b["last"] - b["first"] + 1) == [67, 15, 10, 7, 40]


def test_moon():
    size, hour = moon_eclipse(828, 12, 25)
    assert size > 1 and 2 < hour < 4  # total, in the small hours
    assert all(moon_eclipse(y, 12, 25)[0] < 0 for y in (826, 827, 829, 830))


def test_sun_1496():
    # magnitude 0.957 with discs of equal size: share of the disc covered
    d = 2 * (1 - 0.957)
    covered = (2 * acos(d / 2) - d / 2 * sqrt(4 - d * d)) / pi
    assert round(covered, 3) == 0.945


def test_chain():
    p = 0.9
    assert round(p**5, 2) == 0.59 and round(1 - (1 - p**5) ** 2, 2) == 0.83
    assert round(p**3 * (1 - (1 - p**2) ** 2), 2) == 0.70 and round(p**3, 2) == 0.73
