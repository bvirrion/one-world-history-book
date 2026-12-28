import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import gdp, wages  # noqa: E402


def test_gdp():
    d = (1000 * gdp().set_index("year")).round()
    assert [d.GHA[y] for y in (1920, 1929, 1938)] == [1299, 1834, 1820]
    assert [d.KEN[y] for y in (1926, 1938)] == [1003, 1127] and [d.NGA[y] for y in (1920, 1938)] == [988, 1077]
    assert [d.ZAF[y] for y in (1925, 1932, 1938)] == [2171, 2047, 3118]
    assert round(100 * (d.GHA[1929] / d.GHA[1920] - 1)) == 41 and round(100 * (d.NGA[1938] / d.NGA[1920] - 1)) == 9
    assert round(100 * (d.ZAF[1938] / d.ZAF[1932] - 1)) == 52 and round(100 * (d.KEN[1938] / d.KEN[1926] - 1)) == 12


def test_wages():
    w = wages()
    assert list(w.d1930) == [3.4, 3.2, 1.4, 1.2] and list(w.d1900) == [2.4, 3.3, 1.3, 0.6]


def test_uganda_tax():
    assert round(591395 / 9.30) in range(63500, 64000) and round(591395 / 9.30 / 0.078 / 1e6, 1) == 0.8
    assert round(100 * 788000 / 1.4e6) == 56
