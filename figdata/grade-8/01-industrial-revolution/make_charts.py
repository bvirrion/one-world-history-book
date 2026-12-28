"""Chapter 41 of Book 1: price of fine cotton yarn, and real wages in Britain, both from tables printed in works cited in the ledger of Book 6."""
import csv
from pathlib import Path

from cited import load_cited
from figout import write_table

ROOT = Path(__file__).resolve().parents[3]


def yarn():
    d = load_cited(__file__, "yarn")
    d["shillings"] = d["shillings"].astype(float) + d["pence"].astype(float) / 12
    return d[["year", "shillings"]]


def wages():
    """Clark's and Allen's series as chapter 13 of Book 6 charts them (1770s = 100)."""
    import pandas as pd
    d = pd.read_csv(ROOT / "figdata/nineteenth/13-standards-living-factory-work/out/wages.csv")
    return d[["mid", "clark_i", "allen_i"]]


if __name__ == "__main__":
    write_table(yarn(), __file__, "yarn")
    write_table(wages(), __file__, "wages")
