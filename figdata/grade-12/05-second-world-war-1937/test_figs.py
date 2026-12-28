import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import arms, dead  # noqa: E402


def test_arms():
    d = arms().set_index("country")
    assert d.aircraft.idxmax() == "United States" and d.tanks.idxmax() == "Soviet Union" and len(d) == 6


def test_dead():
    d = dead().set_index("country")
    assert abs(d.military["Soviet Union"] + d.civilian["Soviet Union"] - 26.6) < 0.01
    assert d.low["China"] == 12.8 and abs(d.more["China"] - 7.2) < 0.01
