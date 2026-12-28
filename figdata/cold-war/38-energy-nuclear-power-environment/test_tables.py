from make_tables import deaths, energy


def test_parts_add_up():
    e = energy()
    assert (abs(e[["wood", "coal", "oil", "gas", "electricity"]].sum(axis=1) - e.total) <= 2).all()


def test_rates_fall():
    assert deaths().rate.is_monotonic_decreasing
