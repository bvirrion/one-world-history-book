import atlas
import make_charts as c
import make_maps  # noqa: F401  (splits Tuscany from the Austrian polygon)


def test_income():
    d = c.income().set_index("year")
    assert round(d.italy[1870]) == 2826 and round(d.germany[1870]) == 2931
    assert d.germany[1913] / d.germany[1870] > 1.9 and d.italy[1913] / d.italy[1870] < 1.5
    assert d.italy[1850] > d.germany[1850]


def test_debt():
    d = c.debt().set_index("year")
    assert 85 < d.italy[1870] < 95 and d.italy.max() > 115
    assert d.germany.dropna().max() < 60


def test_tuscany_apart():
    tuscany = atlas.polity("Tuscany", 1858)
    assert tuscany and all(9.5 < p[0] < 13 and 42 < p[1] < 44.6 for q in tuscany for p in q[0])
    assert all(max(p[0] for p in q[0]) >= 13 for q in atlas.polity("Austrian Empire", 1858))
