import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import sugar  # noqa: E402


def test_sugar():
    d = sugar().set_index("year")["thousand"]
    assert d[1506] == 230 and d[1537] == 46
    assert round(d[1600] / d[1506], 1) == 5.2
    assert 5 <= 230 / 46 <= 5.01


def test_long():
    # Long's own arithmetic, 1761 to 1768
    assert 146805 - 800 == 146005
    assert 166904 - 146000 == 20904
    assert 42000 - 20904 == 21096
    assert round(21096 / 7) == 3014
    assert round(100 * 3014 / ((146000 + 166904) / 2), 1) == 1.9
    assert round(100 * 6000 / 146000, 1) == 4.1


def test_antonil():
    v = [2535142, 344650, 614400, 201800, 48000]
    assert sum(v) == 3743992
    assert [round(100 * x / sum(v)) for x in v] == [68, 9, 16, 5, 1]


def test_barbados_1679():
    assert round(100 * 20572 / 37700) == 55 and round(100 * 181 / 2943) == 6
    assert round(20572 / 181) == 114
    assert round((37700 - 20572) / (2943 - 181)) == 6


def test_people():
    assert 30000 + 10000 + 1400 + 250000 == 291400
    assert round(100 * 250 / 291.4) == 86
    assert round(100 * 434429 / (434429 + 30831 + 24848)) == 89
    assert round(750 / 300, 1) == 2.5
    assert 8866 - 1349 == 7517 and round(100 * 7517 / 14000) == 54
    assert 153 - 121 == 32
