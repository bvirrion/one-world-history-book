import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import deaths, fleetcost, latitude  # noqa: E402


def test_deaths():
    d = deaths()
    assert list(d.percent) == [63, 92, 65, 3]
    assert (d.lost < d.sailed).all()


def test_cost_misses_the_printed_total_by_4000():
    assert fleetcost().maravedis.sum() == 8747125 == 8751125 - 4000


def test_latitude_in_km():
    assert list(latitude().km) == [1222, 252, 74, 33]
