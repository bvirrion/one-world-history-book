import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cited import load_cited  # noqa: E402
from make_charts import elections, gdp  # noqa: E402

HERE = str(Path(__file__).parent / "make_charts.py")


def test_gdp():
    d = gdp().set_index("year")
    assert [round(1000 * d.IND[y]) for y in (1913, 1929, 1933, 1945)] == [1073, 1160, 1116, 1058]
    assert round(1000 * d.IDN[1929]) == 1702 and round(1000 * d.JPN[1929]) == 3665
    assert round(100 * (d.IND[1933] / d.IND[1929] - 1)) == -4
    assert 1.2 < d.JPN[1913] / d.LKA[1913] < 1.3
    assert round(d.JPN[1913] / d.IND[1913], 1) == 2.3 and round(d.JPN[1938] / d.IND[1938], 1) == 4.0


def test_elections():
    e = load_cited(HERE, "elections")
    assert int(e.congress.astype(int).sum()) == 709 and int(e.seats.astype(int).sum()) == 1585
    s = elections().share
    assert (s > 50).sum() == 5 and round(s.iloc[0]) == 74 and round(s.iloc[-1]) == 10
    assert round(100 * 709 / 1585) == 45 and round(100 * 104 / 482) == 22
