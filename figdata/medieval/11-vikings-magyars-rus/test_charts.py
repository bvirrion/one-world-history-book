"""The seven payments, all but that of 1014 rising, add up to the total printed in the exercises."""
import csv
from pathlib import Path


def test_tribute():
    v = [float(r["thousand"]) for r in csv.DictReader((Path(__file__).resolve().parent / "out/tribute.csv").open())]
    assert len(v) == 7 and v[5] == 21 and v[:5] + v[6:] == sorted(v[:5] + v[6:]) and sum(v) == 231.5
