import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import africa, ranges  # noqa: E402


def test_africa():
    t = africa().set_index("century")
    assert t["sahara"].sum() == 1950
    assert t["east"].sum() == 1000
    # thirds of a century: per year
    assert t.loc[1500, "sahara"] / 100 == 5.5


def test_ranges():
    r = ranges().set_index("trade")
    atlantic = [13363, 50762, 61007, 152373, 352842, 315050, 488064, 719675, 1088908, 1471726, 1925314, 2008670]
    assert sum(atlantic) == 8647754 and r.loc["Atlantic", "low"] == round(sum(atlantic) / 1e6, 2)
    assert round(1000 + 12.5 + 14.8 + 156.8) == 1184 and round(1000 + 25 + 27.3 + 189.3) == 1242
    assert 2511 * 0.56 > 1400


def test_davis():
    # 34,000 slaves with a quarter to be replaced each year; a century of it
    assert 8500 * 4 == 34000 and 8500 * 100 == 850000
    assert 850000 + 475000 == 1325000


def test_dan():
    assert 25000 + 7000 + 1500 + 450 == 33950
    assert 15000 * 2 == 30000


def test_others():
    assert round(100 * 73 / 79) == 92 and round(100 * 49 / 79) == 62
    assert round(100 * 53 / 336) == 16
    assert round(100 * 94 / 120) == 78
    assert round(3.64 / (2511 * 0.44) * 1e6, -1) == 3290
