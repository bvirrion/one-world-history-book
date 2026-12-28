"""Lea's classes add up to his total of 636 sentences."""
import csv
from pathlib import Path


def test_gui():
    v = [int(r["number"]) for r in csv.DictReader((Path(__file__).resolve().parent / "src/gui.csv").open())]
    assert sum(v) == 636
