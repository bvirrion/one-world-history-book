from make_charts import registered


def test_registered():
    d = registered()
    assert list(d.millions) == [59.6, 21.0, 34.1, 43.4, 53.3, 49.2]


def test_growth_too_fast_for_births():
    p = registered().set_index("year").people
    rate = (p[75] / p[57]) ** (1 / 18) - 1
    assert 0.027 < rate < 0.028


def test_household():
    assert round(59594978 / 12233062, 2) == 4.87
    assert round(8270536 * 100 / 12233062) == 68


def test_budget():
    assert 5 * 1.5 * 12 == 90
