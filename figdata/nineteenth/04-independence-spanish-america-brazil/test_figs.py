import make_charts as c


def test_loans():
    d = c.loans()
    assert abs(d.nominal.sum() - 20.166) < 0.001          # the table's total without Central America
    assert (d.realised < d.nominal).all()


def test_income():
    p = c.income("PER").set_index("year").gdppc
    assert p[1825] < p[1800] < p[1870]
