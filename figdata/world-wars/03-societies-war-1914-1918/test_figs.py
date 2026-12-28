import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cited import load_cited  # noqa: E402
from make_charts import __file__ as SRC, prices, revenue_share, spending, women  # noqa: E402


def test_women_add_up_to_the_printed_totals():
    d = load_cited(SRC, "women")
    a, b = d.y1914.astype(float).sum(), d.y1918.astype(float).sum()
    assert (a, b) == (5965400, 7310400)          # the report prints 5,966,000 and 7,311,000
    assert women().change.sum() == 1345
    assert ((d.y1918.astype(float) - d.y1914.astype(float)) / 1000 - d.change.astype(float)).abs().max() == 0


def test_spending():
    d = spending().set_index("year")
    assert d.loc[1916, "uk"] == 63.7 and d.loc[1917, "de"] == 59.0 and d.loc[1918, "us"] == 16.6


def test_prices_and_revenue():
    last = prices().set_index("year").loc[1918].round(0)
    assert [int(last[c]) for c in ("de", "it", "es", "fr", "uk")] == [313, 264, 218, 210, 202]
    assert [round(revenue_share()[c]) for c in ("GBR", "ITA", "FRA")] == [37, 35, 21]
