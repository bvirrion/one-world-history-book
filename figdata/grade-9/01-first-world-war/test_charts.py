from make_charts import dead


def test_dead():
    d = dead()
    assert len(d) == 8 and d.share.is_monotonic_decreasing
