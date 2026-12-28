import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import estimates, income  # noqa: E402


def test_estimates_in_order_and_range():
    d = estimates()
    assert list(d.pos) == [5, 4, 3, 2, 1]
    assert (d.high >= d.low).all() and d.high.max() == 1200 and d.low.min() == 300


def test_income_fell_in_the_war_and_recovered():
    d = income().set_index("year").TUR
    assert d[1918] < 0.6 * d[1913] and d[1939] > d[1913]
