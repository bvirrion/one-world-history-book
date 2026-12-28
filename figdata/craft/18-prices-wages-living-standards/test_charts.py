from make_charts import labour, mean_taken, recruits


def test_labour():
    d = labour()
    assert list(d["silver100"].astype(int)) == [100, 80, 45, 33, 29, 26, 25]
    assert list(d["ratio100"].astype(int)) == [100, 99, 52, 53, 43, 50, 62]


def test_recruits():
    d = recruits()
    n = d["taken"].sum()
    assert abs(n - 678) < 3
    assert abs((d["height"] * d["taken"]).sum() / n - 168.4) < 0.1
    assert round(mean_taken(), 1) == 168.4 and round(mean_taken(mean=163.0), 1) == 167.6
