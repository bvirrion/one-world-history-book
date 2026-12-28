import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from econdata import maddison  # noqa: E402
from make_charts import grain, industry, losses  # noqa: E402


def test_losses_sorted():
    d = losses()
    assert len(d) == 10 and d.rate.is_monotonic_increasing and d.rate.iloc[-1] == 207.5


def test_share_taken():
    d = grain().set_index("year")
    share = (100 * d.taken / (d.taken + d.left)).round()
    assert list(share) == [33, 43, 46]
    assert list(d.left) == [15.5, 9.5, 4.9]


def test_growth_rates_by_index():
    d = industry().set_index("year")
    rate = {c: round(100 * ((d[c][1940] / 100) ** (1 / 12) - 1), 1) for c in d.columns}
    assert rate == {"official": 16.8, "moorsteen": 10.1, "nutter": 9.9, "jasny": 11.0}


def test_income_printed_in_the_text():
    m = maddison()
    g = m[(m.iso3 == "SUN")].set_index("year").gdppc.round(0)
    assert [g[y] for y in (1913, 1928, 1932, 1937, 1940)] == [2254, 2184, 2294, 3437, 3417]
