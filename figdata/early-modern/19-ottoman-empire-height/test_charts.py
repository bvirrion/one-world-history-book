from make_charts import prices


def test_silver_prices_are_coin_prices_times_silver_content():
    d = prices()
    base = 1.17 / (1.2 * 0.85)
    assert ((d["coins"] * d["grams"] * base / d["silver"] - 1).abs() < 0.12).all()


def test_coin_prices_rise_thirteenfold_silver_prices_do_not():
    d = prices().set_index("decade")
    assert 12.5 < d["coins"][1790] / d["coins"][1520] < 13.5
    assert d["silver"][1790] / d["silver"][1520] < 1.1
