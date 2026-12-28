"""The seven classes of the chart make 94 per cent of the 283,242 people counted."""
import csv
from pathlib import Path


def test_domesday():
    v = [int(r["number"]) for r in csv.DictReader((Path(__file__).resolve().parent / "src/domesday.csv").open())]
    assert sum(v) == 266966 and round(sum(v) / 283242, 2) == 0.94
