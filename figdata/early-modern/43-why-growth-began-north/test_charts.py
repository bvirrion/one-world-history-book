from make_charts import efficiency, income


def value(country, year):
    return int(income(country).set_index("year")[country][year])


def test_china_against_britain():
    assert round(100 * value("china", 1700) / value("britain", 1700)) in (70, 71)
    assert round(100 * value("china", 1800) / value("britain", 1800)) == 30


def test_the_netherlands_lead_from_1500_to_1750():
    for y in (1500, 1600, 1650, 1700, 1750):
        assert value("netherlands", y) > value("britain", y)


def test_only_japan_grows_in_asia_after_1600():
    assert value("japan", 1800) > value("japan", 1600)
    assert value("china", 1800) < value("china", 1600)
    assert value("india", 1800) < value("india", 1600)


def test_england_ten_times_the_old_world_rate():
    g = list(efficiency().growth.astype(float))
    assert 10 < g[2] / g[1] < 12
