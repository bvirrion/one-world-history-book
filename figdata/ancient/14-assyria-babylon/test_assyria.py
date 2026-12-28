from make_charts import deported


def test_one_king_per_bar():
    d = deported()
    assert ((d[["k1", "k2", "k3"]] > 0).sum(axis=1) == 1).all()


def test_sum_printed_in_the_text():
    assert deported().people.sum() == 848270
