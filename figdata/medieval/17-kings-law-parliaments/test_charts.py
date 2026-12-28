"""Every clause from 1 to 63 is sorted once, and the printed counts are the lengths of the lists."""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def subjects():
    space = {}
    text = (HERE / "make_charts.py").read_text()
    exec(re.search(r"SUBJECTS = \{.*?\n\}", text, re.S).group(0), space)
    return space["SUBJECTS"]


def test_each_clause_once():
    assert sorted(n for v in subjects().values() for n in v) == list(range(1, 64))


def test_counts_match():
    rows = {r["subject"]: int(r["clauses"]) for r in csv.DictReader((HERE / "src/clauses.csv").open())}
    assert rows == {k: len(v) for k, v in subjects().items()}
