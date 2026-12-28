import make_charts as c


def test_written():
    d = c.written()
    assert (d[["accounts", "lists", "literature"]].astype(float).sum(axis=1) == 100).all()


def test_root():
    v = 1 + 24 / 60 + 51 / 3600 + 10 / 216000
    assert abs(v - 2 ** 0.5) < 1e-6 and abs(30 * v - (42 + 25 / 60 + 35 / 3600)) < 1e-4
