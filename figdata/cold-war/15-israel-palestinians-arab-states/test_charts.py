"""Numbers printed in chapter 15."""
from cited import load_cited
from econdata import maddison


def test_refugees():
    c = load_cited(__file__, "refugees")
    assert (c.low <= c.high).all() and c.low.min() == 520000 and c.high.max() == 1000000


def test_lebanon():
    d = maddison(["LBN"], since=1970, until=1991).set_index("year").gdppc
    assert round(d[1973]) == 8397 and round(d[1990]) == 3086
