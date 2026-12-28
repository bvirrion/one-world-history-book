from make_tables import openness, prices


def test_openness():
    d = openness().set_index("year")
    assert abs(d.germany[1950] - 9.2) < 0.1 and abs(d.germany[1990] - 23.8) < 0.1
    assert abs(d.france[1958] - 8.9) < 0.1 and abs(d.france[1973] - 14.0) < 0.1
    assert abs(d.britain[1958] - 14.9) < 0.1 and abs(d.britain[1973] - 16.4) < 0.1


def test_prices():
    p = prices().set_index("product").percent
    assert p["Butter"] == 504 and p["Wheat"] == 195
