import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import people, prices  # noqa: E402


def test_people():
    p = people()
    share = 100 * p.jews / (p.muslims + p.jews + p.christians)
    print(share.round(1).tolist())
    assert 11 < share[0] < 11.5 and 16.5 < share[1] < 17.5 and 33 < share[2] < 34


def test_prices():
    p = prices().set_index("year")
    assert p.nominal[1974] == 10.41 and p.real[1980] == p.real.max() and len(p) == 20
