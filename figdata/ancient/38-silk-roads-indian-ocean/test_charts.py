from make_charts import estimates


def test_ranges():
    c, p = estimates("customs"), estimates("people")
    assert (c.low <= c.high).all() and (p.low <= p.high).all()
    assert c.low.min() == 10 and c.high.max() == 270
    assert p.low.min() == 170 and p.high.max() == 400


def test_hermapollon():
    whole, duty, rest = 9215803, 2303951, 6911852
    assert duty + rest == whole and round(whole / 4) == 2303951
    assert round(120 * duty / 1e6) == 276 and round(100 * duty / 1e6) == 230


def test_budget_share():
    assert round(75 / 800 * 100) == 9 and round(120 / 800 * 100) == 15
    assert round(75 / 1000 * 100) == 8 and round(120 / 1000 * 100) == 12


def test_voyage():
    assert 12 + 12 + 40 == 64 and 65 * 1 == 65
