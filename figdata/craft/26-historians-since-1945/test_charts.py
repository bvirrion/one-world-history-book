from make_charts import heights, letters, order_share, times


def test_letters():
    d = letters().set_index("place")
    assert len(d) == 10 and d["letters"].sum() == 607
    assert d.loc["Venice", "speed"] == 55 and d.loc["Cologne", "speed"] == 62
    assert d.loc["Hamburg", "speed"] == 24 and d.loc["London", "speed"] == 27
    assert d.loc["Lisbon", "speed"] == 40 and d.loc["Madrid", "speed"] == 41
    assert times("Hamburg", "Antwerp") == 2.2


def test_heights():
    d = heights()
    assert d["males"].iloc[-1] == 16.9 and d["females"].iloc[3] == 15.8


def test_order():
    assert order_share() == 28
