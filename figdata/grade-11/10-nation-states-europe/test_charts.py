import make_charts as c


def test_peoples():
    d = c.peoples()
    assert len(d) == 9
    assert 25 < d.austria.sum() < 26.11 and 16.4 < d.hungary.sum() < 16.84
