from make_charts import gold


def test_weights():
    d = gold().set_index("king")
    w = (d.grams + d.other).round(1)
    assert w["Samudragupta"] == 7.5 and w["Skandagupta"] == 8.8 and w["Vishnugupta"] == 9.1
    assert d.percent.idxmax() == "Samudragupta" and d.percent.idxmin() == "Vishnugupta"
    assert round(3.41 / 6.32, 2) == 0.54


def test_endowment():
    assert 2000 * 0.01 * 12 == 240 == 20 * 12
    assert 1000 * 0.0075 * 12 == 90
    assert 70000 / 35 == 2000


def test_eras():
    assert 78 + 72 == 150 and 320 + 136 == 456 and 126 + 26 in (152, 153) and 320 + 191 == 511
