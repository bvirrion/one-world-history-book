from make_charts import embarked


def test_embarked():
    d = embarked()
    v = list(d["thousand"])
    assert len(v) == 7 and max(v) == v[3]
    assert 3850 < sum(v[4:]) < 3900
