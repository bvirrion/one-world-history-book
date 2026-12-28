"""Numbers printed in chapter 21."""
from make_charts import tolls
from make_maps import ARMY, COUNT, PARTY, PERSON, RIVAL


def test_tolls():
    t = tolls()
    assert (t.low < t.high).all() and list(t.high / t.low) == [3, 5, 2.5, 3, 3]


def test_rule():
    # the source also has Comoros (army), Cape Verde, Sao Tome, Seychelles (one party), Mauritius (rival parties), Namibia (settlers)
    assert len(ARMY) + 1 == COUNT["army"] and len(PARTY) + 3 == COUNT["party"] and len(PERSON) == COUNT["person"] and len(RIVAL) + 1 == COUNT["rival"]
    assert sum(COUNT.values()) == 45
