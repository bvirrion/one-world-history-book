"""Vault heights; the numbers of the exercises on hours, on the clock weight, on Utrecht and on uniform acceleration."""
import csv
from pathlib import Path


def rows():
    return {r["place"]: r for r in csv.DictReader((Path(__file__).resolve().parent / "src/vaults.csv").open())}


def test_heights():
    m = {k: round(float(r["feet"]) * 0.3048) for k, r in rows().items()}
    assert m["Laon"] == 24 and m["Beauvais"] == 47 and m["Amiens"] == 42 and m["Salisbury"] == 26
    assert max(m, key=m.get) == "Beauvais"
    assert round(50 * 0.3048) == 15


def test_unequal_hours():
    assert 16 * 60 / 12 == 80
    assert 8 * 60 / 12 == 40


def test_clock_weight():
    assert 24 * 1.2 == 28.799999999999997 or round(24 * 1.2, 1) == 28.8


def test_utrecht():
    assert (1527 - 1395) * 81 == 10692


def test_mean_speed():
    assert 0.5 * 8 * 12 == 48 == 4 * 12
    assert 0.5 * 6 * 4 == 12 and 48 - 12 == 36


def test_canterbury_pillars():
    assert 6 + 4 + 10 + 8 == 28
