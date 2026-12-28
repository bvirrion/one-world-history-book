import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import income, losses  # noqa: E402


def test_income():
    d = income().set_index("year").gdppc
    assert d[1913] == 2254 and d[1921] == 838 and d[1928] == 2184 and d[1937] == 3437 and d.idxmin() == 1921


def test_losses():
    d = losses()
    assert len(d) == 10 and d.rate.is_monotonic_increasing and d.rate.iloc[-1] == 207.5
