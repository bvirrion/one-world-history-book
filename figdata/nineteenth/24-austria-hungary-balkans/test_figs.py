import atlas
import make_charts as c


def test_regions():
    d = c.regions().set_index("region").astype({"y1870": float, "y1910": float})
    growth = d.y1910 / d.y1870
    assert growth["Croatia-Slavonia"] > 1.6 > growth["Bohemia"] > growth["Lower Austria"]
    assert 3.39 < d.y1870["Lower Austria"] / d.y1870["Dalmatia"] < 3.41


def test_macedonia():
    d = c.macedonia().set_index("count")
    assert d.bulgarians["Bulgarian"] > 50 and d.serbs["Serbian"] > 70 and d.greeks["Greek"] < 40
    assert (abs(d.drop(columns="row").sum(axis=1) - 100) < 0.2).all()


def test_states():
    for name in ("Albania", "Kingdom of Bulgaria", "Kingdom of Serbia"):
        assert atlas.polity(name, 1914)
    assert atlas.polity("Principality of Bulgaria", 1880)


def test_literacy():
    d = c.literacy().set_index("language").astype({"y1880": float, "y1900": float})
    assert (d.y1900 > d.y1880).all() and d.y1900["Romanian"] / d.y1880["Romanian"] > 2
