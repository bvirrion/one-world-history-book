import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import company, moment, southsea, table  # noqa: E402


def test_moment():
    assert moment("15 July 1719") == 1719.539
    c = company()["time"]
    assert list(c) == sorted(c)


def test_debt():
    d = table("debt").set_index("year")["debt"]
    # war raises it, peace lowers it a little
    assert round(d[1714] - d[1701], 1) == 37.3
    assert round(d[1722] - d[1739], 1) == 8.3
    assert round(d[1748] - d[1739], 1) == 31.3
    assert round(d[1764] - d[1755], 1) == 67.3
    assert round(d[1764] - d[1775], 1) == 10.5
    assert round(38 / 60, 2) == 0.63


def test_text():
    # Bank loan 1694: 96,000 of interest on 1.2 million
    assert 1_200_000 * 0.08 == 96_000
    # years' purchase
    assert 100 / 8 == 12.5 and round(100 / 3) == 33
    # Tontine of 1693: 10 per cent of a million, then 7
    assert 1_000_000 * 0.07 == 70_000
    # clipped coin, 1695
    assert round(100 * 114 / 220) == 52
    # lottery 1694
    assert 100_000 * 10 == 1_000_000 and 1_000_000 // 40 // 10 == 2_500
    # South Sea: 1,000 pounds of stock bought in July, sold in November
    s = southsea().set_index("month")["price"]
    assert round(100 * (1 - s[11] / s[7])) == 86 or round(100 * (1 - s[11] / s[7]), 1) == 86.5
    # an annuity of 100 a year valued at 20 years' purchase and paid in shares
    assert 100 * 20 == 2000
    # Visa
    assert round(100 * (1 - 1700 / 2211)) == 23
    assert round(1600 * 0.03) == 48
    # Paid by the king before the System 90, after 48
    assert 14.6 * 0.62 < 9.1
