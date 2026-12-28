import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import shares  # noqa: E402


def test_shares():
    s = shares().set_index("place")["share"]
    assert s["Saint-Domingue"] == round(100 * 434429 / (434429 + 30831 + 24848), 1)
    assert s["Jamaica"] == round(100 * 250000 / 291400, 1)
    assert s["Mauritius and Réunion"] == round(100 * 94 / 120, 1)
    assert s["Cape Colony"] == round(100 * 17396 / (17396 + 13028), 1)
    assert list(s) == sorted(s, reverse=True)


def test_text():
    assert 434429 + 30831 + 24848 == 490108
    # Minas: two slaves in a hundred freed each year; chance to be freed within thirty years
    assert round(100 * (1 - 0.98**30)) == 45
    # Cattle of Bokman aside: Im Bok paid 2,000 seok for four sons
    assert 2000 / 4 == 500
    # the two public counts of Korea
    assert 36974 + 29093 == 66067
