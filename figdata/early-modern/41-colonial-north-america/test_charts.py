from make_charts import growth, regions


def test_the_colonies_double_in_about_25_years():
    t = growth().set_index("year").total
    for y in range(1700, 1741, 10):
        assert 1.28 < t[y + 10] / t[y] < 1.47
    assert 8 < t[1770] / t[1700] < 9


def test_regions_add_up_to_the_total_without_kentucky_and_tennessee():
    assert regions().total.sum() == 2148076 - 15700 - 1000
    assert regions().black.sum() == 459822 - 2500 - 200


def test_two_in_five_in_the_chesapeake():
    s = list(regions().share.round())
    assert s == [3, 6, 39, 45]
