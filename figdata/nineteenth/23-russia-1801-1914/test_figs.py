import atlas
import make_charts as c
import make_maps as m


def test_income():
    d = c.income().set_index("year")
    assert round(d.russia[1870]) == 1596 and round(d.russia[1913]) == 2254
    assert d.germany[1913] / d.russia[1913] > d.germany[1870] / d.russia[1870]


def test_migrants():
    d = c.migrants().set_index("year")
    assert round(d.went.sum()) == 2333 and round(d.returned.sum()) == 368
    assert d.went.idxmax() == 1908


def test_circassia_covers_sochi():
    lon, lat = 39.7, 43.6
    assert min(p[0] for p in m.CIRCASSIA) < lon < max(p[0] for p in m.CIRCASSIA)
    assert atlas.polity("Russian Empire", 1801) and atlas.polity("Russian Empire", 1914)
