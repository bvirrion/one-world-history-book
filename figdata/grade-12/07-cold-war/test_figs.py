import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import ratio, wars  # noqa: E402


def test_ratio():
    d = ratio().set_index("year")
    assert round(d.ratio[1950]) == 35 and round(d.ratio[1975]) == 44 and round(d.ratio[1989]) == 36
    assert d.person.max() < 45


def test_wars():
    d = wars()
    assert len(d) == 4 and (d.more > 0).all()
