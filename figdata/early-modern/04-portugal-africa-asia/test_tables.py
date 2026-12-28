import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import pepper, ships  # noqa: E402


def test_ships():
    d = ships()
    assert d.out.sum() == 885 and d.back.sum() == 439
    assert (d.back < d.out).all()


def test_pepper_stays_near_or_below_european_use():
    d = pepper()
    assert len(d) == 11
    assert d.quintals.max() < 30000
    assert d.set_index("decade").tonnes[1510] == 1535
