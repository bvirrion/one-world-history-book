import make_charts as c


def test_gap():
    d = c.gap().set_index("kcal")["gap"]
    assert abs(d[23.0] - 3.895) < 1e-6 and d.max() < 5.4 and len(d) == 251


def test_first():
    d = c.first()
    assert len(d) == 9 and d.firm.max() == 55 and d.early.max() == 210
