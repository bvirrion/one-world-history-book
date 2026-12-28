import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import gdp, suspensions, world  # noqa: E402
from make_maps import falls  # noqa: E402


def test_suspensions():
    d = suspensions().set_index("year").banks
    assert len(d) == 13 and d.loc[1930:1933].sum() == 9106 and d.loc[1921:1929].max() == 976


def test_gdp():
    d = gdp().set_index("year")
    assert (d.loc[1929] == 100).all()
    assert round(d.USA[1933]) == 67 and round(d.DEU[1932]) == 83 and round(d.CHL[1932]) == 52


def test_world():
    d = world().set_index("year")
    assert d.industry[1932] < d.trade[1932] < d.food[1932]


def test_map_classes():
    f = falls()
    assert set(f[f >= 30].index) == {"CHL", "CUB", "CAN", "USA", "NIC"}
    assert f["SWE"] < 5 < f["GBR"] < 15 < f["DEU"] < 30 and f["SUN"] < 0
