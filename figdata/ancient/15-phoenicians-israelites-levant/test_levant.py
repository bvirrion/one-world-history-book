from make_charts import founding


def test_ranges():
    d = founding()
    assert (d.start > d.end).all() and len(d) == 4


def test_timaeus_date():
    assert 776 + 38 == 814 and "814" in set(founding().writer.astype(str))
