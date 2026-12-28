import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import cars_per_1000, electric, gdppc_1935, modelt, radio, us_prices  # noqa: E402
from make_maps import BRITISH, PLACES  # noqa: E402


def test_cars_per_1000():
    want = {"USA": 177, "AUS": 70, "FRA": 41, "GBR": 32, "SWE": 17, "DEU": 13, "JPN": 0.8}
    got = cars_per_1000()
    for c, v in want.items():
        assert abs(got[c] - v) <= (0.05 if v < 1 else 0.501), (c, got[c])


def test_gdppc():  # printed in the table of the chapter, to the nearest hundred
    want = {"USA": 9700, "AUS": 8500, "FRA": 6500, "GBR": 9200, "SWE": 7200, "DEU": 6600, "JPN": 3800}
    got = gdppc_1935()
    assert all(round(got[c], -2) == v for c, v in want.items()), got


def test_modelt():
    d = modelt().set_index("year")
    p = us_prices()
    assert d.price[1917] == 360 and d.price[1910] == 950
    assert round(p[1917] / p[1910], 2) == 1.35
    assert round(360 / (p[1917] / p[1910])) == 267
    assert round(d.thousand[1917] / d.thousand[1910]) == 42


def test_homes():
    e, r = electric().set_index("year"), radio().set_index("year")
    assert e["all"].loc[1929:1934].max() - e["all"].loc[1929:1934].min() < 2
    assert e.farms[1941] == 35.0 and r.million[1939] == 27.5
    assert r.million.is_monotonic_increasing


def test_route():
    assert all(n in PLACES for n in BRITISH)
