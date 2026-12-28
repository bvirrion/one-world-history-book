import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import gdp, monthly  # noqa: E402


def test_monthly():
    d = monthly()
    assert len(d) == 48 and d.wholesale.iloc[-1] == 1261600000000 and d.dollar.iloc[36] == 4281


def test_gdp():
    d = gdp().set_index("year")
    assert (d.loc[1929] == 100).all() and d.loc[1932, "USA"] == 70.1 and d.loc[1937, "GBR"] == 113.0 and d.loc[1935, "FRA"] == 86.7
