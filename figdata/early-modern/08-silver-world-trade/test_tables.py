import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import mexico, prices, silver  # noqa: E402

PESO = 450 / 2380 * 226.9  # grams of fine silver in the peso of account of Potosí (450 maravedís)


def test_seville_total():
    # 1551-1660, five years at a time: a little less than the whole of 1503-1660 (16,886 t)
    assert 16400 < silver().seville.sum() * 5 < 16886


def test_acosta_against_the_registers():
    s = silver().set_index("year").potosi
    assert round(PESO, 1) == 42.9
    assert round(35e6 * PESO / 1e6, -2) == 1500 and round(76e6 * PESO / 1e6, -2) == 3300
    late = s[1573] + 5 * (s[1578] + s[1583])
    early = 5 * (s[1553] + s[1558] + s[1563] + s[1568]) + 4 * s[1573]
    assert abs(late - 1436) <= 5 and round(early, -2) == 1300


def test_prices():
    p = prices().set_index("year")
    assert round((p.spain[1603] / 100) ** (1 / 98) * 100 - 100, 1) == 1.3
    assert round((p.england[1648] / 100) ** (1 / 143) * 100 - 100, 1) == 1.4
    assert p.spain[1558] < 200 < p.england[1553]


def test_mexico():
    m = mexico()
    assert round(m.million.sum()) == 1276
    assert 5.2 < m.million.iloc[-1] / m.million.iloc[0] < 5.3


def test_exercises():
    assert round(100 * 25.5 / 43.5) == 59
    assert round(100 * 325 / 7500, 1) == 4.3
    # a week of 150,000 to 200,000 pesos, 50 weeks: 7.5 to 10 million a year, a fifth 1.5 to 2 million
    assert 150000 * 50 / 5 == 1.5e6 and 200000 * 50 / 5 == 2e6
