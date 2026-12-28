from make_charts import killed


def test_six_texts_in_increasing_order():
    v = list(killed()["killed"])
    assert len(v) == 6 and v == sorted(v)


def test_highest_is_about_fourteen_times_the_lowest():
    v = list(killed()["killed"])
    assert 13 < v[-1] / v[0] < 14
