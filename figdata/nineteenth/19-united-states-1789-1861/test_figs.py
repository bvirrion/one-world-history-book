import make_charts as c


def test_census():
    d = c.census().set_index("year")
    assert (d.slaves.diff().dropna() > 0).all() and (d.free.diff().dropna() > 0).all()
    assert abs(d.slaves[1860] + d.free[1860] - 4.442) < 0.001      # total printed in Negro Population 1790-1915
