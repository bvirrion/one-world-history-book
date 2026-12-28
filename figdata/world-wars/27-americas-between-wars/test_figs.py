import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import immigrants, income  # noqa: E402


def test_immigrants_cover_the_years():
    d = immigrants()
    assert list(d.year) == list(range(1910, 1941))
    assert d.set_index("year").thousands[1914] == 1218.5


def test_income_printed_in_the_text():
    g = (income().set_index("year") * 1000).round(0).astype(int)
    assert [g.USA[y] for y in (1929, 1932, 1941)] == [11954, 8380, 13553]
    assert [g.ARG[y] for y in (1929, 1932, 1941)] == [6961, 5614, 6861]
    assert [g.BRA[y] for y in (1929, 1932, 1941)] == [1465, 1312, 1683]
    fall = {c: round(100 * (1 - g[c][1932] / g[c][1929])) for c in ("ARG", "USA", "CHL", "BRA")}
    assert fall == {"ARG": 19, "USA": 30, "CHL": 48, "BRA": 10}
