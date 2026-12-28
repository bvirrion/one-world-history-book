import atlas
import make_charts as c


def test_income():
    d = c.income().set_index("year")
    assert [d.loc[1870, k] for k in ("argentina", "chile", "brazil", "peru")] == [2340, 1868, 1084, 1675]
    assert [d.loc[1913, k] for k in ("argentina", "chile", "brazil", "peru")] == [6052, 4836, 1046, 1645]
    assert d.loc[1889, "peru"] == 901


def test_coffee():
    d = c.coffee().astype({"price": float})
    assert d.price.max() == 97 and d.price.min() == 40 and len(d) == 6


def test_map():
    for y in (1880, 1914):
        assert atlas.polity("Republic of Chile", y)
