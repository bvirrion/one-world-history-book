from make_charts import table


def test_population_grows_fast_then_stands_still():
    p = table("population").set_index("year")["million"]
    assert 1.8 < p[1721] / p[1600] < 1.9
    assert abs(p[1804] / p[1721] - 1) < 0.03


def test_share_in_towns_doubles_in_the_first_half_of_the_seventeenth_century():
    t = table("towns").set_index("year")["share"]
    assert t[1650] / t[1600] > 2
    assert t[1850] < t[1650]
