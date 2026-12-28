import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import monthly, prices, reparations  # noqa: E402

PARITY = 4.198
DOLLAR = {(1920, 1): 64.80, (1920, 6): 39.13, (1921, 12): 191.93, (1922, 7): 493.22, (1922, 12): 7589.27, (1923, 1): 17972,
          (1923, 7): 353412, (1923, 8): 4620455, (1923, 12): 4.2e12}


def test_index_agrees_with_the_marks_per_dollar():
    d = monthly()
    for (y, m), marks in DOLLAR.items():
        r = d[(d.t - (y + (m - 0.5) / 12)).abs() < 1e-6].dollar.iloc[0]
        assert abs(r / (marks / PARITY) - 1) < 0.005, (y, m)


def test_monthly_order():
    d = monthly()
    assert len(d) == 48 and d.notna().all().all()
    assert (d.dollar[40:] > d.money[40:]).all()          # in the last months money lags behind the dollar
    assert (d.dollar.pct_change()[30:36] > 0).all()


def test_prices():
    d = prices().set_index("year")
    assert round(d.USA[1920]) == 202 and round(d.GBR[1920]) == 257 and round(d.FRA[1920]) == 366 and round(d.SWE[1920]) == 274
    assert 590 < d.FRA[1929] < 610


def test_reparations():
    d = reparations()
    assert d.reparations[:7].sum() == 10146 and d.borrowed[:7].sum() == 19988
