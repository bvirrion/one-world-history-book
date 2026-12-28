"""Numbers printed in chapter 43."""
from make_charts import level, table


def test_leave():
    p = table("leave").set_index("month").persons
    assert p.sum() == 343894
    assert p.loc[1:7].sum() == 55970 and p.idxmax() == 11
    assert round(100 * p.loc[8:12].sum() / p.sum()) == 84


def test_prices():
    assert round(level(0, 12), 1) == 7.4
    assert round(level(12, 13), 2) == 1.79
    assert round(level(12, 15), 2) == 2.32
