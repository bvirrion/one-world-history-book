"""The yearly tests add up to the totals quoted in the chapter."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    return [{k: int(float(v)) for k, v in r.items()} for r in csv.DictReader(open(HERE / "out" / f"{name}.csv"))]


def test_totals():
    t = rows("tests")
    us, su, other = (sum(r[k] for r in t) for k in ("us", "ussr", "others"))
    assert (us, su, us + su + other) == (1024, 715, 2025)
    assert max(t, key=lambda r: r["us"] + r["ussr"] + r["others"])["year"] == 1962


def test_peak():
    assert max(rows("stockpile"), key=lambda r: r["warheads"]) == {"year": 1967, "warheads": 31255}
