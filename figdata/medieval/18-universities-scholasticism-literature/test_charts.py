"""The plotted counts are the counts of the listed dates."""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load():
    space = {}
    text = (HERE / "make_charts.py").read_text()
    exec(re.search(r"FOUNDED = \{.*?\n\}\n", text, re.S).group(0), space)
    exec(re.search(r"def counts.*?return out\n", text, re.S).group(0), space)
    return space


def test_counts():
    s = load()
    rows = list(csv.DictReader((HERE / "src/founded.csv").open()))
    for region in s["FOUNDED"]:
        assert [int(r[region]) for r in rows] == s["counts"](region)


def test_total():
    s = load()
    assert sum(len(v) for v in s["FOUNDED"].values()) == 68
