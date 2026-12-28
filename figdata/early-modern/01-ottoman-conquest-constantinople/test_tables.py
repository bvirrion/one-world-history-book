import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import households  # noqa: E402


def test_totals_of_the_register():
    d = households()
    assert d.istanbul.sum() == 14803
    assert d.galata.sum() == 1521
    assert d.istanbul.sum() + d.galata.sum() == 16324
