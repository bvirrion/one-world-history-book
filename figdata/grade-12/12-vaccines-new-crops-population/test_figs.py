import make_charts as c
import make_maps as m


def test_births():
    d = c.births().set_index("year")
    assert 46 < d.births[1960] < 48 and 5 < d.deaths[1991] < 7


def test_grain():
    d = c.grain().set_index("year")
    assert d.harvest[1991] > d.people[1991] > d.land[1991] > 100


def test_children():
    d = c.children().set_index("year")
    assert d.THA[1990] < 2.1 and d.KEN[1960] > 7


def test_classes():
    r = m.rates()
    assert m.style(r["ITA"]) != m.style(r["IND"])
    assert 2 < m.weighted(m.GROUPS[("Union of Soviet Socialist Republics", 1990)]) < 2.6
