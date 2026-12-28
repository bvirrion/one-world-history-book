import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import spending  # noqa: E402


def test_spending():
    d = spending().set_index("year")
    assert list(d.index) == list(range(1913, 1919)) and d.loc[1913, ["uk", "fr", "de"]].max() == 10
    assert d.loc[1917, "de"] == 59 and d.loc[1916, "uk"] == 63.7
