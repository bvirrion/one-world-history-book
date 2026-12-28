import make_tables as t


def test_budget():
    d = t.budget().set_index("year")
    assert 90 < d.debt[1948] < 100 and 30 < d.debt[1981] < 33 and 52 < d.debt[1990] < 56
    assert d.spending[1990] > d.revenue[1990]


def test_crime_complete():
    c = t.crime()
    assert list(c.year) == list(range(1960, 1992))
    assert c.murder.max() == 10.2


def test_voters_rise_everywhere():
    v = t.voters()
    assert (v.after > v.before).all() and len(v) == 7
