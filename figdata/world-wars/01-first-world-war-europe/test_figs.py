import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import dead, german  # noqa: E402
from make_maps import COMMON, JULY, MARCH, NOVEMBER  # noqa: E402


def test_dead():
    d = dead()
    assert len(d) == 8 and d.share.is_monotonic_decreasing
    assert abs(d.dead.sum() - (9442 - 599 - 198 - 71)) <= 1      # the table's total without other allies, British Empire and French colonies


def test_german_estimate_uses_forty_per_cent():
    d = german()
    assert abs(d.gross.sum() - 12.9225) < 1e-9 and abs(d.lost.sum() - 5.169) < 0.001
    assert ((d.lost / d.gross - 0.4).abs() < 0.001).all()


def test_front_lines():
    assert MARCH[0] == JULY[0] and MARCH[-1] == JULY[-1] == COMMON[0] and NOVEMBER[-1] in COMMON
    west = min(x for x, _ in JULY)
    assert west < min(x for x, _ in MARCH) < min(x for x, _ in NOVEMBER)
