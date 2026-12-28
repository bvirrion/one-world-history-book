import make_charts as c


def test_energy():
    d = c.energy().set_index("decade")
    assert abs(d.loc[1750].coal / d.loc[1750].sum() - 0.61) < 0.005 and abs(d.loc[1850].coal / d.loc[1850].sum() - 0.92) < 0.005


def test_wages():
    d = c.wages().set_index("mid")
    assert d.clark[1865] == 160.0 and abs(d.allen[1865] - 156.6) < 0.05
    assert d.clark[1815] < 105 and d.allen[1795] > 110


def test_young():
    d = c.young()
    assert (d["first"] > d["last"]).all()
