import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import income, votes  # noqa: E402


def test_votes_shares():
    d = votes()
    assert len(d) == 6 and (d.sr + d.bol <= 100).all()
    assert d.bol.iloc[-1] == 25 and round(100 * 16.5 / 36.26) in (45, 46)


def test_income_lowest_in_1921():
    d = income().set_index("year").gdppc
    assert d.idxmin() == 1921 and d[1921] < 0.4 * d[1913]
    assert d[1928] < d[1913]
