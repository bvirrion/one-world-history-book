from make_charts import holders, martyrs, sons, touch


def test_touch():
    d = touch()
    assert len(d) == 7 and d["people"].max() == 1736 and d["people"].min() == 197


def test_sums():
    assert sons() == 9.6
    assert martyrs() == 1472
    assert martyrs() // 10 == 147
    assert holders() == 73
