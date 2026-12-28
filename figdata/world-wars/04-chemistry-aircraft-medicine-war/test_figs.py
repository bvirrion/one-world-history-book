import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cited import load_cited  # noqa: E402
from make_charts import __file__ as SRC, aircraft, fatality, nitrogen  # noqa: E402

TOTALS = {"y1913": 136214, "y1914": 114696, "y1915": 257393, "y1916": 311180, "y1917": 391920, "y1918": 489610}


def test_nitrogen_adds_up_to_the_printed_production():
    d = load_cited(SRC, "nitrogen").set_index("year")
    for y, total in TOTALS.items():
        assert int(d.loc[y, "byproduct"]) + int(d.loc[y, "fixed"]) == total
    n = nitrogen().set_index("year")
    assert n.loc[1918, "fixed"] == 294.5 and n.loc[1913, "chile"] == 120.8 and n.loc[1913, "fixed"] == 10.5


def test_rates_follow_from_the_counts():
    assert list(fatality().rate) == [round(100 * 1221 / 70552, 1), round(100 * (13691 - 1221) / (224089 - 70552), 1),
                                     round(100 * 5899 / 185706, 1), 7.6]
    assert 599 + 66 + 7 + 546 + 3 == 1221 and 27711 + 6834 + 1843 + 33587 + 577 == 70552


def test_aircraft():
    assert list(aircraft().frames) == [68.0, 55.1, 47.6, 20.0, 15.0]
    assert 187526 + 126544 + 33042 == 347112 and 275 + 171 + 110 == 556 and 520 + 195 + 142 == 857
