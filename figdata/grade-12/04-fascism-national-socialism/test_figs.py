import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import gains, unemployment, votes  # noqa: E402


def test_votes():
    d = votes()
    assert len(d) == 7 and d.nsdap.max() == 43.9 and d.nsdap.min() == 2.6


def test_unemployment():
    d = unemployment().set_index("year").unemp
    assert d[1932] == 17.2 and d[1938] == 1.3 and d.idxmax() == 1932


def test_gains():
    d = gains().set_index("year")
    assert (d.loc[1928] == 100).all() and d.wage[1938] == 105 and d.germany[1938] > 120
