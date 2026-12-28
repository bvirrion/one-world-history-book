import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import FOCAL_MM, SECOND, dismissed, eclipse, stars  # noqa: E402
from make_maps import MOVES, PLACES  # noqa: E402


def test_eclipse_errors():
    d = eclipse()
    lo, hi = d["shift"] - 3 * d.error, d["shift"] + 3 * d.error
    assert lo[0] > 0.87 and lo[1] < 0.87  # Sobral excludes the half deflection at three probable errors, Principe does not
    assert lo[0] < 1.75 < hi[0] and lo[1] < 1.75 < hi[1]
    assert round((1.98 - 1.75) / 0.12, 1) == 1.9 and round((1.98 - 0.87) / 0.12) == 9 and round((1.61 - 0.87) / 0.30, 1) == 2.5


def test_stars():
    d = stars()
    assert round(d.observed.sum(), 2) == 4.45 and round(d.calculated.sum(), 2) == 4.06
    assert round(d.observed.sum() / d.calculated.sum(), 2) == 1.10
    assert round(1.75 * d.observed.sum() / d.calculated.sum(), 2) == 1.92


def test_plate():
    assert round(1.02 * SECOND * FOCAL_MM, 3) == 0.029
    assert round(1.75 * SECOND * FOCAL_MM, 2) == 0.05
    assert round(0.02 / (1.75 * SECOND) / 1000, 1) == 2.4


def test_dismissed():
    d = dismissed().set_index("x")
    n = d.number[1] / (d.scientists[1] / 100)
    assert round(n) == 340
    ratio = (d.citations[1] / d.number[1]) / ((100 - d.citations[1]) / (n - d.number[1]))
    assert round(ratio) == 10
    assert round(((100 - 23.4) / 85.9) and (23.4 / 14.1) / ((100 - 23.4) / 85.9), 1) == 1.9


def test_moves():
    assert all(p in PLACES for route in MOVES.values() for p in route)
