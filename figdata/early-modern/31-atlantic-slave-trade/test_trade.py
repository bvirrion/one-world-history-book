import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import flags  # noqa: E402

LATER = 1876992 + 1770978 + 225609


def test_rows_add_up():
    d = flags()
    assert (d[["portugal", "britain", "france", "others"]].sum(axis=1) - d["total"]).abs().max() <= 1


def test_whole_trade():
    d = flags()
    assert abs(d["total"].sum() + LATER - 12521337) <= 3
    assert LATER == 3873579


def test_others_are_the_four_small_flags():
    # Spain, Netherlands, U.S.A., Denmark/Baltic
    assert 12601 + 100526 + 0 + 653 == 113780
    assert 4239 + 132330 + 84580 + 17508 == 238657
    assert 6415 + 40773 + 67443 + 39199 == 153830


def test_shares_of_the_text():
    assert round(100 * 5848266 / 12521337) == 47
    assert round(100 * 3259441 / 12521337) == 26
    assert round(100 * 1381404 / 12521337) == 11
    d = flags().set_index("start")
    # Britain leads from 1726 to 1800
    assert (d.loc[1726:, "britain"] > d.loc[1726:, "portugal"]).all()
    assert (d.loc[:1701, "britain"] < d.loc[:1701, "portugal"]).all()
    # after 1700: 1501-1700 is about 17 per cent
    assert round(100 * d.loc[:1676, "total"].sum() / 12521337) == 17
    # a quarter of a century from 1776: 80,000 a year
    assert round(d.loc[1776, "total"] / 25, -4) == 80000
    # 1701-1800, a little over half of the whole trade
    assert round(100 * d.loc[1701:, "total"].sum() / 12521337) == 52


def test_losses():
    assert round(12.5 - 10.7, 1) == 1.8
    assert 0.14 < 1.8 / 12.5 < 0.145
    assert round(100 * 105 / 380) == 28


def test_manning():
    assert round(100 * (10.8 / 9.7 - 1)) == 11


def test_zong():
    assert 54 + 42 + 26 == 122 and 122 + 10 == 132
    assert 122 * 30 == 3660
    assert 440 - 208 == 232
    assert round(440 / 19) == 23 and round(380 / 11) == 35
