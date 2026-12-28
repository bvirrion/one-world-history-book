import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_tables import dockers, exports, rates  # noqa: E402


def test_exports():
    d = exports().set_index("year")
    assert len(d) == 32
    assert round(d.current_bn[1960]) == 123 and round(d.current_bn[1991]) == 3548
    assert 660 < d.real_index[1991] < 672


def test_rates():
    d = rates().set_index("year")
    assert d.loc[1960, ["mark", "yen", "pound"]].eq(100).all()
    assert d.yen[1970] == 100 and d.yen[1991] > 260 and d.pound[1991] < 70


def test_dockers():
    d = dockers().set_index("year").workers
    assert d[1960] == 29250 and d[1980] == 5793 and d.is_monotonic_decreasing is False
