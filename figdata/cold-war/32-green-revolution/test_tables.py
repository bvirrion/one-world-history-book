import make_tables as t


def test_yields_quoted_in_the_text():
    y = t.yields()
    assert (y.loc[1961, "india"], y.loc[1991, "india"]) == (0.947, 1.914)
    assert y.loc[1991, "china"] > 4.2 and y.loc[1991, "africa"] < 1.1


def test_area():
    a = t.newarea().set_index("year")
    assert abs(a.loc[1973].sum() - 32.4741) < 1e-6 and abs(a.loc[1966].sum() - 0.0587) < 1e-9


def test_land_or_yield():
    f, land = t.split(1950, 1960)
    assert round(100 * land) == 36
    f, land = t.split(1970, 1990)
    assert 1.62 < f < 1.63 and round(100 * land) == 6


def test_land_or_yield_between_averages():
    f, land = t.split3(1951, 1960)
    assert 1.48 < f < 1.50 and round(100 * land) in (40, 41)
    f, land = t.split3(1970, 1990)
    assert 1.64 < f < 1.66 and round(100 * land) == 3


def test_food_per_person():
    m = t.food().groupby("period")[["cereals", "pulses"]].mean()
    assert round(m.loc[1961, "cereals"]) == 400 and round(m.loc[1986, "cereals"]) == 434
    assert round(m.loc[1961, "pulses"]) == 61 and round(m.loc[1986, "pulses"]) == 40
