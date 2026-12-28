from make_charts import counts, sites


def test_counts_match_the_published_list():
    c = counts()
    assert c.rock.sum() == 29 and c.pillar.sum() == 7
    assert list(c.rock) == [5, 9, 2, 2, 11]
    assert list(c.pillar) == [0, 7, 0, 0, 0]


def test_inside_the_map():
    d = sites()
    assert d.lon.between(60, 92).all() and d.lat.between(5, 37).all()


def test_dates_of_the_greek_kings():
    """All five kings of edict 13 reign together from 261 to about 255 BC; the edict is of year 12 or 13."""
    reigns = [(261, 246), (285, 247), (276, 239), (300, 250), (272, 255)]
    start, end = min(a for a, _ in reigns), max(b for _, b in reigns)
    assert (start, end) == (261, 255)
    assert (start + 13, end + 12) == (274, 267)


def test_army_and_city():
    assert round(80 * 0.185, 1) == 14.8 and round(15 * 0.185, 1) == 2.8
    assert 600_000 * 365 // 1000 == 219_000 and 219_000 * 4 == 876_000
    assert 400_000 * 365 // 1000 == 146_000 and 146_000 * 4 == 584_000 and 146_000 * 6 == 876_000
    assert 9_000 * 150 * 365 / 1000 == 492_750
