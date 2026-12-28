from make_tables import divorce, tv, usmarital


def test_married_women_drive_the_rise():
    d = usmarital().set_index("year")
    rise = d.loc[1991] - d.loc[1960]
    assert rise.married > 25 and rise.single < 10 and rise.other < 10


def test_american_divorce_rose_before_1970_and_fell_after_1980():
    d = divorce().set_index("year").usa
    assert d[1970] > d[1960] and d[1988] < d[1980]


def test_tv_order():
    d = tv()
    assert d.sets.is_monotonic_decreasing and d.pos.is_monotonic_decreasing
