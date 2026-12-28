from make_maps import CITIES, sizes
from make_tables import fertility, rates, world


def test_fertility_printed_values():
    t = fertility().set_index("year")
    assert [round(t.loc[y, "china"], 1) for y in (1965, 1970, 1980, 1990)] == [6.6, 6.1, 2.7, 2.5]
    assert [round(t.loc[y, "korea"], 1) for y in (1960, 1970, 1980, 1990)] == [6.0, 4.5, 2.8, 1.6]
    assert [round(t.loc[y, "brazil"], 1) for y in (1960, 1970, 1980, 1990)] == [6.0, 4.9, 4.0, 2.9] or round(t.loc[1960, "brazil"], 2) == 6.05
    assert [round(t.loc[y, "india"], 1) for y in (1960, 1970, 1980, 1990)] == [5.9, 5.6, 4.8, 4.0]
    assert min(t["nigeria"]) > 6.3


def test_rates_printed_values():
    t = rates().set_index("year")
    assert (round(t.loc[1960, "b_in"]), round(t.loc[1991, "b_in"])) == (43, 32)
    assert (round(t.loc[1960, "d_in"]), round(t.loc[1991, "d_in"], 1)) == (19, 10.5)
    assert (round(t.loc[1960, "b_kr"]), round(t.loc[1991, "b_kr"])) == (42, 16)
    assert (round(t.loc[1960, "d_kr"]), round(t.loc[1991, "d_kr"])) == (13, 6)


def test_growth_fell_while_the_number_added_rose():
    t = world().set_index("year")
    assert t["percent"].max() < 2.2 and 1963 <= t["percent"].idxmax() <= 1971
    assert t.loc[1970, "added"] < t.loc[1988, "added"] and t.loc[1988, "percent"] < t.loc[1970, "percent"]


def test_cities():
    s = sizes()
    assert len(s) == len(CITIES) and s.notna().all().all()
    assert (round(s.loc["NGA", 1960], 1), round(s.loc["NGA", 1990], 1)) == (0.8, 4.8)
    assert s.loc["GBR", 1990] < s.loc["GBR", 1960]
