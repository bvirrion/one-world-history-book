import make_tables as t


def test_peaks():
    a = t.averages().set_index("iso")
    assert a.peakyear.to_dict() == {"JPN": 1974, "GBR": 1975, "ITA": 1980, "FRA": 1974, "USA": 1980, "DEU": 1973}
    assert abs(a.peak["GBR"] - 22.7) < 0.1 and abs(a.peak["JPN"] - 24.5) < 0.1


def test_money_and_prices():
    a, b = t.money(1970, 1980), t.money(1980, 1990)
    assert len(a) == len(b) == 16
    assert a.excess.corr(a.prices) > 0.85 and b.excess.corr(b.prices) < 0.7
    uk = b.set_index("iso3").loc["GBR"]
    assert uk.money > 13 and uk.prices < 6
