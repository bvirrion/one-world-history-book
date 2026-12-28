from make_charts import revenue


def test_delhi_in_rupees_as_printed_in_the_ain():
    d = revenue().set_index("province")["dams"]
    assert int(d["Delhi"] / 40) == 15040388


def test_total_of_the_twelve_is_about_a_hundred_million_rupees():
    assert 101 < revenue()["millions"].sum() < 103


def test_order_is_decreasing():
    v = list(revenue()["dams"])
    assert v == sorted(v, reverse=True)
