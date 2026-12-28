from make_charts import bengal, china, excess


def test_china():
    assert round(excess(1, 1), 1) == 17.3
    assert round(excess(0.8, 0.8), 1) == 21.6
    assert round(excess(0.8, 0.6), 1) == 39.9
    assert china()["share"].tolist() == [100, 95, 90, 85, 80, 75, 70, 65, 60, 55]


def test_bengal():
    d = bengal().astype(float)
    assert len(d) == 12 and (d["deaths"] > d["normal"]).all()
    # the report's own half-year totals: 1,304,323 and 981,228 registered, 626,048 and 558,857 on average
    assert abs(d["deaths"][:6].sum() - 1304.3) < 3 and abs(d["deaths"][6:].sum() - 981.2) < 3
    assert abs(d["normal"][:6].sum() - 626.0) < 3 and abs(d["normal"][6:].sum() - 558.9) < 3
