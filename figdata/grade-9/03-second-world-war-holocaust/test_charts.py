from make_charts import dead


def test_dead():
    d = dead()
    assert len(d) == 7 and abs(d.military[0] + d.civilian[0] - 26.6) < 1e-6
    assert d.undivided.sum() == 12.8 and d.military[1] == 0
