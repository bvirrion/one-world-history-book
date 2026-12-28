import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def col(name, c):
    with open(os.path.join(HERE, "out", name + ".csv"), encoding="utf-8") as f:
        return [float(r[c]) for r in csv.DictReader(f)]


def test_speed():
    assert col("speed", "km") == [4, 13, 32, 46]


def test_ocean():
    assert col("ocean", "days") == [36, 15, 1.4]
