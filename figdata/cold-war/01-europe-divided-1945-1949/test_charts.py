"""The credits are loans plus property credits of the State Department's table; the totals agree with its first column."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
TABLE = {"United Kingdom": (6925, 4098, 641), "France": (4040, 1372, 749), "Italy": (2175, 198, 209), "Soviet Union": (465, 0, 223),
         "Poland": (443, 40, 38), "Greece": (1211, 15, 97), "Netherlands": (1030, 352, 81), "Finland": (128, 101, 25)}


def test_totals():
    rows = {r["country"]: r for r in csv.DictReader(open(HERE / "out" / "us_aid.csv"))}
    for c, (total, loans, prop) in TABLE.items():
        assert int(rows[c]["credits"]) == loans + prop
        assert abs(int(rows[c]["credits"]) + int(rows[c]["grants"]) - total) <= 1
