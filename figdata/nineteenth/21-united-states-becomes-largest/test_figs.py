import make_charts as c
import make_maps as m


def test_output():
    d = c.output().set_index("year")
    assert (d.usa > d.britain).all() and (d.usa > d.germany).all()
    assert d.usa[1913] > d.britain[1913] + d.germany[1913]
    assert d.usa[1870] < d.britain[1870] + d.germany[1870]


def test_prices():
    d = c.prices().set_index("year")
    assert (d.loc[1870] == 100).all()
    assert d.living[1900] > 60 and d.rails[1900] < 35 and d.oil[1900] < 35
    assert d.rails[1898] == d.rails.min()


def test_lines_meet():
    ends = [m.NY_CHICAGO[-1], m.LAKE_SHORE[-1], m.UNION_CENTRAL[0], m.NORTHERN[0], m.SANTA_FE[0]]
    assert len(set(ends)) == 1 and m.SANTA_FE[-1] == m.SOUTHERN[-1]
    for line in m.LINES.values():
        assert all(-125 < x < -66 and 25 < y < 49.1 for x, y in line)
