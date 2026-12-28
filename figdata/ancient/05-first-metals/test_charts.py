import make_charts as c


def test_hardness():
    d = c.hardness()
    assert len(d) == 8
    assert d[d["last"] == "annealed"].hv.max() < 110 and d[d["last"] == "hammered"].hv.min() > 115
