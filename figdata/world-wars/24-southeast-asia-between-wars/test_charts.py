import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import gdp, rubber  # noqa: E402


def test_gdp():
    d = (1000 * gdp().set_index("year")).round()
    assert [d.MYS[y] for y in (1922, 1925, 1929, 1938)] == [2405, 1733, 3220, 2515]
    assert [d.PHL[y] for y in (1929, 1934)] == [2252, 2149] and [d.IDN[y] for y in (1929, 1934)] == [1702, 1465]
    assert round(100 * (d.IDN[1934] / d.IDN[1929] - 1)) == -14 and round(100 * (d.PHL[1934] / d.PHL[1929] - 1)) == -5
    assert round(100 * (d.MYS[1938] / d.MYS[1929] - 1)) == -22


def test_rubber():
    r = rubber()
    assert round(100 * r.british[0] / 300) == 68 and round(100 * r.british[1] / 604) == 57
    assert round(100 * (r.british[1] / r.british[0] - 1)) == 69 and round(100 * (r.other[1] / r.other[0] - 1)) == 166
