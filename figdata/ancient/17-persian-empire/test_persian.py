from make_charts import tribute


def test_total_of_herodotus():
    d = tribute()
    assert len(d) == 20
    silver = d[d.metal == "silver"]
    assert silver.talents.sum() == 7600
    assert round(silver.euboic.sum()) == 9880
    assert d[d.metal == "gold"].euboic.sum() == 4680
    assert round(d.euboic.sum()) == 14560


def test_manuscript_reading_does_not_add_up():
    assert round(7600 * 70 / 60) == 8867      # neither 9,540 (manuscripts) nor 9,880


def test_ration_tablet():
    assert 19 * 3 + 6 * 1 + 19 * 2 + 6 * 1 == 107 and 19 + 6 + 19 + 6 == 50


def test_army_bread():
    assert 5_283_220 // 48 == 110_067
