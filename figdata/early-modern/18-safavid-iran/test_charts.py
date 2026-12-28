from make_charts import silk


def test_provinces_add_up_to_chardins_total():
    assert silk()["bales"].sum() == 22000


def test_gilan_is_almost_half():
    d = silk().set_index("place")["bales"]
    assert 0.45 < d["Gilan"] / d.sum() < 0.46
