import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import minorities  # noqa: E402


def test_shares_from_the_census_tables():
    d = minorities().set_index("pos").share
    assert d[5] == round(100 - 66.91, 1) and d[4] == round(100 - 68.9, 1)
    assert d[3] == round(100 - 71.9, 1) and d[2] == round(100 - 77.01 - 8.15, 1)
