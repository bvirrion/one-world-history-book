from make_charts import ships


def test_britain_ahead():
    t = ships().set_index("year")
    assert (t.britain > t.france).all()
    assert t.britain[1756] - t.france[1756] == 67
