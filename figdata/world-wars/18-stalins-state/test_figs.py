import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import camps, sentences  # noqa: E402


def test_two_years_stand_out():
    d = sentences().set_index("year")
    assert round(d.death[1937] + d.death[1938], 2) == 764.59
    assert d.death.drop([1937, 1938]).max() == 55.79
    assert len(d) == 25 and (d.other >= 0).all()


def test_death_share_1938():
    d = sentences().set_index("year")
    assert round(100 * d.death[1938] / d.sentenced[1938]) == 59
    assert round(100 * d.death[1936] / d.sentenced[1936], 1) == 0.4


def test_camps():
    d = camps().set_index("year").prisoners
    assert d[1930] == 179.0 and d.idxmax() == 1941 and d[1941] == 1500.5 and d[1944] == 663.6
    assert round(d[1937] / d[1930], 1) == 4.6
