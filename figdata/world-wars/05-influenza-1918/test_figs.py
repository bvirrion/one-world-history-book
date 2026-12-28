import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cited import load_cited  # noqa: E402
from make_charts import __file__ as SRC, india, london, world  # noqa: E402

COORG = 2014


def test_london_weeks_run_on_and_peak_in_week_44():
    d = london().set_index("x").deaths
    assert list(d.index) == list(range(24, 69))
    assert d.idxmax() == 44 and d[44] == 338 + 461 + 1163 + 351 + 145
    assert d[45] == 308 + 404 + 1215 + 355 + 151 and d[61] == 53 + 78 + 380 + 188 + 109
    assert d.loc[53:].idxmax() == 61 and d.loc[:40].idxmax() == 28


def test_india_adds_up_to_the_total_in_the_report():
    d = load_cited(SRC, "india")
    assert round((d.deaths.astype(int).sum() + COORG) / 1e6, 1) == 7.1
    assert india().rate.is_monotonic_decreasing


def test_world():
    d = world().set_index("pos")
    assert d.loc[2, "high"] == 100 and d.loc[1, "low"] == 17.4


def test_rates_in_the_text():
    assert round(100 * 7542 / 38178, 1) == 19.8 and round(100 * 3265 / 10988, 1) == 29.7
    assert round(100 * 139471 / 2616805, 1) == 5.3 and round(100 * 6270 / 73651, 1) == 8.5
    assert round(1000 * 6270 / 304854, 1) == 20.6 and round(100 * 1163 / 2458) == 47
