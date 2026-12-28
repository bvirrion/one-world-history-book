"""Rogers's pounds, shillings and eighths of a penny (p. 230) against the decimal shillings; the famine falls."""
import csv
from pathlib import Path

SRC = Path(__file__).resolve().parent / "src"
WHEAT = [(4, 11.375), (5, 6.375), (8, 4.375), (14, 10.875), (15, 11.875), (8, 3.5), (4, 6.5), (5, 9.625), (6, 5), (11, 7.75), (8, 11.875), (7, 5.375)]
BARLEY = [(3, 11), (4, 0.375), (5, 4), (13, 1), (8, 9.625), (5, 7.125), (3, 5.5), (3, 5.375), (4, 1.75), (8, 5), (6, 6), (4, 4.125)]


def rows(name):
    return list(csv.DictReader((SRC / name).open()))


def test_prices():
    for r, w, b in zip(rows("prices.csv"), WHEAT, BARLEY, strict=True):
        assert abs(float(r["wheat"]) - (w[0] + w[1] / 12)) < 0.0051
        assert abs(float(r["barley"]) - (b[0] + b[1] / 12)) < 0.0051


def test_famine_fall():
    p = {int(r["year"]): float(r["people"]) for r in rows("population.csv")}
    assert round(100 * (1 - p[1325] / p[1315])) == 12
