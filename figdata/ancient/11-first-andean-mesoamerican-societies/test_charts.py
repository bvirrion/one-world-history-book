import make_charts as c


def test_percent_follows_from_counts():
    d = c.maize().astype({"samples": float, "positive": float, "percent": float})
    # 12 of 16 is 75 exactly; pollen, tools and human samples round to the printed share
    assert ((100 * d.positive / d.samples).round().astype(int) == d.percent.astype(int)).all()


def test_volumes_rise():
    v = c.volumes().volume.astype(float)
    assert (v.diff().dropna() > 0).all() and v.iloc[-1] / v.iloc[0] > 20
