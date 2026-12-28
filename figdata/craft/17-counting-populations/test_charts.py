from make_charts import ages, england, span


def test_ages():
    d = ages()
    assert len(d) == 40
    five = d[d["age"].astype(int) % 5 == 0]
    assert len(five) == 8
    assert abs(five["la_share"].sum() * 5 / 1000 - 1.938) < 0.002
    assert abs(five["ma_share"].sum() * 5 / 1000 - 1.474) < 0.002


def test_england():
    assert len(england()) == 11 and len(span()) == 2
