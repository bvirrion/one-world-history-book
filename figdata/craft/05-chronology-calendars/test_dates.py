from make_charts import *


def test_anchors():
    assert gregorian(1978, 1, 1) == 2443510  # USNO: JD 2443509.5 at 0h
    assert julian(-4712, 1, 1) == 0
    assert weekday(julian(1582, 10, 4)) == "Thursday" and julian(1582, 10, 4) + 1 == gregorian(1582, 10, 15)
    for f in (julian, gregorian):
        for n in range(1684532, 2450000, 997):
            assert f(*back(n, f)) == n


def test_reforms():
    assert julian(1752, 9, 2) + 1 == gregorian(1752, 9, 14)
    assert weekday(julian(1752, 9, 2)) == "Wednesday"
    assert julian(1918, 1, 31) + 1 == gregorian(1918, 2, 14)
    assert [gap(y) for y in (1582, 1690, 1750, 1850, 1917, 2050)] == [10, 10, 11, 12, 13, 13]


def test_other_calendars():
    assert weekday(hijri(1, 1, 1)) == "Friday" and hijri(1, 1, 1) == julian(622, 7, 16)
    assert hijri(1362, 1, 1) == gregorian(1943, 1, 8)  # worked example of the Encyclopaedia Britannica, 1911
    assert ethiopian(1881, 8, 25) == gregorian(1889, 5, 2)  # treaty of Addis Ababa, article 2
    assert ethiopian(1889, 2, 17) == gregorian(1896, 10, 26)  # the same treaty, date line
    assert republican(2, 11, 9) == gregorian(1794, 7, 27)
    assert republican(8, 2, 18) == gregorian(1799, 11, 9)
    assert republican(13, 12, 22) == gregorian(1805, 9, 9)  # napoleon.org
    assert republican(14, 4, 11) == gregorian(1806, 1, 1)
    assert long_count(gregorian(-3113, 8, 11)) == (0, 0, 0, 0, 0)


def test_cycle():
    assert cycle60(gregorian(1912, 2, 18)) == 1  # see also the 60 days of the Qing ticket
    assert gregorian(1736, 7, 19) - gregorian(1736, 5, 20) == 60


def test_cycle_reaches_back_to_720_bc():
    assert cycle60(julian(-719, 2, 22)) == 6  # Spring and Autumn Annals, Duke Yin, year 3: day jisi, eclipse
