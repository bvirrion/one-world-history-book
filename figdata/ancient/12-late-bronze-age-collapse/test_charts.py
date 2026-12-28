import make_charts as c


def test_ranges():
    d = c.destructions().set_index("place")
    assert (d.half >= 0).all()
    assert d.half["Ugarit"] == 3.5 and d.mid["Ugarit"] == -1189.5
    span = (d.mid + d.half).max() - (d.mid - d.half).min()
    assert span == 150  # 1200 to 1050


def test_cargo_sorted():
    n = c.cargo().number.astype(int)
    assert (n.diff().dropna() < 0).all() and n.sum() == 800
