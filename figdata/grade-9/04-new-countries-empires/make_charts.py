"""Chapter 51 of Book 1: African members of the United Nations at the end of each year (table made for Book 8, chapter 20)."""
import pandas as pd
from pathlib import Path
from figout import write_table

SRC = Path(__file__).resolve().parents[2] / "cold-war" / "20-end-empire-africa" / "out" / "members.csv"


def members():
    return pd.read_csv(SRC)


if __name__ == "__main__":
    write_table(members(), __file__, "members")
