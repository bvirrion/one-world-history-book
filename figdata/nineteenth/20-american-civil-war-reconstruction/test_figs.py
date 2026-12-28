import make_charts as c
import make_maps as m


def test_cotton():
    d = c.cotton().set_index("year").bales
    assert d.idxmin() == 1865 and d[1865] == 0.3
    assert (d.loc[1861:1877] < d[1860]).all() and d[1879] > d[1860]


def test_illiteracy():
    d = c.illiteracy()
    assert (d.black.diff().dropna() < 0).all() and (d.white.diff().dropna() < 0).all() and (d.black > d.white).all()


def test_states():
    where = {"seven": [(-84.4, 33.75), (-90.2, 32.3), (-81.0, 34.0), (-97.7, 30.3), (-82.5, 28.5), (-92.0, 31.0), (-87.0, 33.0)],
             "four": [(-77.45, 37.5), (-79.5, 35.7), (-86.8, 36.1), (-92.3, 34.7), (-80.5, 38.8)],
             "border": [(-92.5, 38.5), (-84.9, 38.0), (-76.7, 39.3), (-75.5, 39.1)],
             None: [(-74.5, 41.5), (-83.0, 40.0), (-97.0, 35.4), (-105.0, 34.5)]}
    for key, points in where.items():
        for p in points:
            assert [k for k, rings in m.GROUPS.items() if any(m.inside(p, r) for r in rings)] == ([key] if key else []), (key, p)
