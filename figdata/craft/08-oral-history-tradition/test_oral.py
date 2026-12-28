from eclipse import distance, shadow_path
from make_charts import GENERATION, SULTANS, TOTAL, nearest, path


def test_against_nasa():
    # places of greatest eclipse printed in NASA's catalogue, whole degrees
    for key, place in {"e1619": (-1, 19), "e1640": (-15, -36), "e1676": (-20, 62), "e1680": (-2, 25), "e1701": (-9, 34)}.items():
        p = [q for q in path(key) if q[0] == 0][0]
        assert abs(p[1] - place[0]) < 0.8 and abs(p[2] - place[1]) < 0.8, key
    p = shadow_path(1734, 5, 3, 10 + 15 / 60 + 56 / 3600, 11, [0])[0]
    assert abs(p[1] - 18) < 0.8 and abs(p[2] - 25) < 0.8


def test_kuba():
    d = {k: nearest(k) for k in TOTAL}
    assert min(d, key=d.get) == "e1680" and 90 < d["e1680"] < 120  # half the zone of totality is 98 km
    assert all(d[k] > TOTAL[k][3] / 2 + 60 for k in d if k != "e1680") and max(d.values()) < 400


def test_sultans():
    assert len(SULTANS) == 36 and SULTANS[-1][2] == 21
    assert 1918 - 35 * GENERATION == 868
    first = {}
    for _, year, g in SULTANS:
        first.setdefault(g, year)
    steps = [first[g + 1] - first[g] for g in range(1, 21)]
    assert sum(steps) == 576 and round(576 / 20, 1) == 28.8 and min(steps) == 8 and max(steps) == 59
    mean = 28.8
    sd = (sum((s - mean) ** 2 for s in steps) / 19) ** 0.5
    assert 14 < sd < 15.5 and 44 < sd * 10 ** 0.5 < 49  # ten generations: about 45 years either way
    assert round((1922 - 1300) / 36, 1) == 17.3
    assert 1876 - 20 * 30 == 1276


def test_iceland():
    assert 1000 - 35 == 965 and 965 - 870 == 95 and 1067 + 7 == 1074


def test_distance():
    assert abs(distance((0, 0), (0, 90)) - 10007.5) < 1


def test_exercise_1640():
    # the place of exercise 8.4, 400 km south of the capital: inside the zone of 1640, late in the afternoon
    place = (-8.6, 21.3)
    date, hour, dt, width = TOTAL["e1640"]
    p = min(path("e1640"), key=lambda q: distance(q[1:], place))
    assert distance(p[1:], place) < width / 2 and distance(place, (-5.0, 21.3)) > 390
    sun_time = hour + p[0] / 60 - dt / 3600 + place[1] / 15 + 0.26  # equation of time in mid-November
    assert 17.2 < sun_time < 17.8
    assert 1890 - 1640 == 250 and 10 * GENERATION == 300 and round(15 * 10 ** 0.5) == 47
