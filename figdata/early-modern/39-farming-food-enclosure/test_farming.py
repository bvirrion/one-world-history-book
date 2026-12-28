import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import table  # noqa: E402


def test_yields():
    y = table("yields").set_index("year")
    # wheat: 75 per cent more in the 1690s than in the 1550s, 2.4 times the 1450s
    assert round(y["wheat"][1695] / y["wheat"][1555], 2) == 1.75
    assert round(y["wheat"][1695] / y["wheat"][1455], 1) == 2.4
    # kilograms per hectare
    k = 60 * 0.454 / 0.4
    assert round(k) == 68
    assert round(y["wheat"][1555] * k, -1) == 610
    assert round(y["wheat"][1695] * k, -1) == 1070


def test_workers():
    w = table("workers").set_index("year")
    assert round(w["england"][1750] / w["england"][1600], 1) == 2.0
    assert w["italy"][1800] < w["italy"][1500]


def test_text():
    # Stillington
    assert round(100 * 60 / 600) == 10
    assert round(100 * 513 / 600, 1) == 85.5 and 600 - 60 - 27 == 513
    assert 89 - 8 - 7 == 74 and round(100 * 74 / 89) == 83
    # cost of a small farm
    assert 12 * 20 == 240
    # fallow share of arable, 1500 and 1700
    assert round(100 * 2.96 / 7.81) == 38 and round(100 * 1.94 / 9.70) == 20
    # enclosed by act
    assert round(100 * 4.77 / 37) == 13
    # food basket
    assert 1223 + 160 + 178 + 104 + 53 + 11 + 212 == 1941
    assert round(100 * 1223 / 1941) == 63
    assert round(182 / 365 * 1000, -2) == 500 and round(182 / 365, 1) == 0.5
