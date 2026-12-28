import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import income, members  # noqa: E402


def test_income_changes_printed_in_the_text():
    d = income().set_index("year")
    assert list(d.ita[[1913, 1922, 1929, 1938]]) == [4057, 3928, 4889, 4981]
    assert list(d.fra[[1922, 1929, 1938]]) == [5754, 7508, 7119] and list(d.esp[[1929, 1938]]) == [4169, 2633]
    assert round(100 * (d.ita[1929] / d.ita[1922] - 1)) == 24 and round(100 * (d.ita[1938] / d.ita[1929] - 1)) == 2
    assert round(100 * (d.fra[1938] / d.fra[1929] - 1)) == -5


def test_members_grow():
    assert members().members.is_monotonic_increasing
