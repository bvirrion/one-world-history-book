import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import output, prices  # noqa: E402


def test_output():
    d = output().set_index("year").round()
    print(d.loc[[1950, 1960, 1973, 1980, 1990, 1991]])
    assert len(d) == 42 and d.JPN[1990] == 29949 and d.KOR[1990] == 13874


def test_prices():
    d = prices().set_index("year")
    print(d.round(1).to_string())
    assert round(d.britain[1975], 1) == 22.7 and round(d.japan[1974], 1) == 24.5 and round(d.usa[1980], 1) == 11.2
