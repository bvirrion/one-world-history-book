"""Chart 1: calendar age minus radiocarbon age (IntCal20). Chart 2: dates of first presence by region (cited)."""
from pathlib import Path

import pandas as pd
from cited import load_cited
from figout import write_table

ROOT = Path(__file__).resolve().parents[3]
POS = {"asia": 5, "europe": 4, "sahul": 3, "siberia": 2, "americas": 1}


def gap():
    d = pd.read_csv(ROOT / "data/derived/intcal20.csv")
    d = d[(d.cal_bp <= 50000) & (d.cal_bp % 200 == 0)].copy()
    d["gap"] = (d.cal_bp - d.c14_age) / 1000
    d["kcal"] = d.cal_bp / 1000
    return d[["kcal", "gap"]]


def first():
    d = load_cited(__file__, "first")
    for c in ("firm", "early"):
        d[c] = pd.to_numeric(d[c]) / 1000
    d["pos"] = d.region.map(POS)
    return d.drop(columns=["ledger", "region"])


if __name__ == "__main__":
    write_table(gap(), __file__, "gap")
    write_table(first(), __file__, "first")
