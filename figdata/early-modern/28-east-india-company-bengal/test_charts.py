from make_charts import table


def rev():
    return table().set_index("year")["rupees"]


def test_the_year_after_the_famine_beats_the_year_before_it():
    assert rev()[1771] > rev()[1768]


def test_the_famine_years_fall_by_less_than_a_seventh():
    r = rev()
    assert 0.13 < 1 - r[1769] / r[1768] < 1 / 7
    assert 0.07 < 1 - r[1770] / r[1768] < 0.09


def test_the_first_year_of_the_diwani_nearly_doubles_the_collection():
    r = rev()
    assert 1.75 < r[1765] / r[1764] < 1.85
