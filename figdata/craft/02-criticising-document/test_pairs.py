import math
from itertools import permutations

from make_charts import chance_same_order, orders_with_one_moved, pairs


def test_order():
    d = pairs()
    assert len(d) == 10
    assert d.dialogues.is_monotonic_increasing and d.protocols.is_monotonic_increasing
    assert round(1 / chance_same_order(10)) == 3628800 and round(1 / chance_same_order(4)) == 24


def test_ratio():
    d = pairs()
    r = d.dialogues / d.protocols
    assert 2.8 < r.min() and r.max() < 4.6
    assert round(r.iloc[-1], 2) == 3.25


def test_one_moved():
    def moved(n):
        base = list(range(n))
        return sum(any([x for x in p if x != k] == [x for x in base if x != k] for k in base) for p in permutations(base))

    assert [moved(n) for n in (2, 4, 7)] == [orders_with_one_moved(n) for n in (2, 4, 7)] == [2, 10, 37]
    assert orders_with_one_moved(11) == 101 and round(math.factorial(11) / 101) == 395216
