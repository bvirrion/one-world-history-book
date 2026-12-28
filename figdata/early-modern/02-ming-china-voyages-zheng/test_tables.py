import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import note_rice, ship_lengths, yuegang  # noqa: E402


def test_notes_lose_value():
    d = note_rice()
    assert d.year.is_monotonic_increasing
    assert d.guan.iloc[-1] / d.guan.iloc[0] == 50


def test_customs():
    d = yuegang()
    assert d.taels.max() == 29000
    assert (d.thousand * 1000 == d.taels).all()


def test_ships():
    assert ship_lengths().metres.max() == 140
