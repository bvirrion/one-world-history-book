import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import carriers, tonnage  # noqa: E402


def test_tonnage_adds_up_to_the_printed_totals():
    d = tonnage()
    assert len(d) == 52
    for year, total in ((1914, 319400), (1915, 1312216), (1916, 2305569), (1917, 6078125), (1918, 2528082)):
        assert abs(d[d.t.astype(int) == year].tons.sum() * 1000 - total) < 0.5
    assert d.loc[d.tons.idxmax(), "t"] == round(1917 + 3.5 / 12, 3)      # April 1917


def test_carriers():
    d = carriers()
    assert list(d.rate) == [17.1, 8.5, 13.4, 4.0, 5.3]
    assert abs(d.dead.sum() * 1000 + 450 + 3735 - 79297) < 0.5
