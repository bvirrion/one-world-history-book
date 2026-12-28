from make_charts import iceland, world

POP = {1784: 49753, 1785: 45428, 1786: 40381, 1787: 39190}


def test_iceland_balance():
    t = iceland().set_index("year")
    for y in (1784, 1785, 1786):
        assert abs(POP[y] - t.deaths[y] + t.births[y] - POP[y + 1]) <= 5


def test_world():
    t = world()
    assert (t.low < t.high).all() and t.low.is_monotonic_increasing
