import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import share  # noqa: E402


def test_share():
    d = share().set_index("country")
    assert len(d) == 13 and d.share["Poland"] == 83 and d.more["Romania"] == 6
    assert ((d.share + d.more + d.rest) == 100).all()


def test_korherr():
    """The report's own sums (g12:korherr-de, g12:korherr-evac)."""
    assert 561000 - 61193 - 352534 - 100516 + 2649 + 1921 == 51327
    assert 6504 + 170642 + 87193 + 1449692 + 41911 + 38571 + 16886 + 532 + 56691 + 4927 == 1873549
