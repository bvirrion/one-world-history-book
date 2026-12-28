from make_charts import bakhshali, sines


def test_table_ends_at_radius_and_is_close():
    d = sines()
    assert len(d) == 24
    assert d["total"].iloc[-1] == 3438
    assert d["error"].abs().max() < 1.5
    assert d["total"].iloc[7] == 1719  # 30 degrees: half the radius


def test_new_dates_are_medieval():
    b = bakhshali()
    new = b[b["round"].astype(int) == 2018]
    assert new["start"].min() >= 700
