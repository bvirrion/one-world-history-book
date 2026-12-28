import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import plague, survival, table  # noqa: E402


def test_halley():
    h = table("halley").set_index("age")["alive"]
    assert all(h.iloc[i] > h.iloc[i + 1] for i in range(len(h) - 1))
    # mean length of life = people / births a year
    assert round(34000 / 1238, 1) == 27.5
    # deaths in the first year, and before six
    assert round(100 * 348 / 1238) == 28 and round(100 * (1238 - 692) / 1238) == 44
    # an even chance for a person of 30
    assert h[55] > h[30] / 2 > h[60]
    # from 20 to 40, 40 to 60, 60 to 80, in per cent
    assert [round(100 * h[a + 20] / h[a]) for a in (20, 40, 60)] == [74, 54, 17]


def test_graunt():
    assert survival("graunt")["alive"].tolist()[:3] == [1000, 640, 400]


def test_plague():
    assert (plague()["width"] > 0).all()


def test_text():
    assert 28708 + 68596 == 97304 and 28708 - 15807 == 12901
    assert round(100 * 68596 / 460000) == 15
    assert round(100 * 4400 / 14934) == 29
    assert round((1 + 1 + 3 + 59 + 71 + 75) / 6) == 35
    assert 6102 / 7496 > 0.8
