import make_figs as f


def test_prices():
    d = f.prices().set_index("district")
    assert len(d) == 21 and d.rail.sum() == 12
    assert d.kg["Bellary"] == 5.9 and d.kg["Ganjam"] == 12.1 and d.kg["Tanjore"] == 7.0
    rail = d[(d.rail == 1)].drop("Malabar")
    assert rail.kg.min() == 5.8 and rail.kg.max() == 7.7
    north = d.loc[["Ganjam", "Vizagapatam", "Godavery", "Kistna"]]
    assert round(north.rice.mean(), 1) == 12.0 and round(rail.rice.mean(), 1) == 7.1
    assert round(30 * 0.4536) == 14 and round(36 * 0.4536) == 16                      # Kurnool, 10 to 12 measures of 3 pounds
    assert round(23 * f.KG_PER_SEER) == 21 and round(8 * f.KG_PER_SEER) == 7          # Bellary, cholum


def test_sums_of_the_chapter():
    assert round(2500 * 365 * 6 / 1e6, 1) == 5.5          # people fed by 2500 tons a day, 1 ton for 6
    assert 1800 + 1100 + 400 + 700 == 4000
    assert round(2240 / 6 / 365, 2) == 1.02               # pounds a head and day
    assert round(5.9 * 3 / 16, 1) == 1.1                  # kg for a wage of three annas at Bellary
