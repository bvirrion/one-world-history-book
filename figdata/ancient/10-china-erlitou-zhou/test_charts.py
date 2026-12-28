import make_charts as c


def test_total_objects():
    assert c.fuhao()["count"].sum() == 1866


def test_span_of_proposals():
    y = c.conquest().year
    assert y.max() - y.min() == 112
    assert (y.diff().dropna() > 0).all()
