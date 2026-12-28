import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import output, rates  # noqa: E402


def test_rates():
    o = rates()
    d, b = o["deaths"].set_index("year").deaths, o["births"].set_index("year").births
    assert d[1960] == 25.4 and b[1960] == 20.9 and d[1960] > b[1960]
    assert 5 < d[1991] < 9 and 15 < b[1991] < 25


def test_output():
    d = output().set_index("year").round()
    assert d.CHN[1978] == 1744 and d.IND[1978] == 1540 and d.TWN[1978] == 7519 and d.CHN[1991] == 3051


def test_measure():
    """The sum printed in the box: excess of 1958-1961 over 1957, for 660 million people."""
    d = rates()["deaths"].set_index("year").deaths
    e = sum(d[y] - d[1957] for y in (1958, 1959, 1960, 1961))
    assert round(e, 1) == 26.2 and round(660 * e / 1000) == 17
