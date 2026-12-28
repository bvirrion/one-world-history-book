"""Chapter 13: iron objects found in Cyprus (cited table) and the calibration curve of radiocarbon, 1000 to 200 BC."""
import pandas as pd
from pathlib import Path

from cited import load_cited
from figout import write_table

ROOT = Path(__file__).resolve().parents[3]
AGE, ERR = 2450, 30      # an example of a laboratory result, years before 1950


def curve():
    d = pd.read_csv(ROOT / "data/derived/intcal20.csv")
    d["year"] = 1950 - d.cal_bp          # negative: BC (one year of difference, no year 0, invisible here)
    d = d[(d.year >= -1000) & (d.year <= -200)].sort_values("year")
    return d[["year", "c14_age", "c14_sigma"]]


def span(age, err):
    """First and last calendar year whose curve value lies within err of the measured age."""
    d = curve()
    k = d[(d.c14_age - age).abs() <= err]
    return int(k.year.min()), int(k.year.max())


def cyprus():
    d = load_cited(__file__, "cyprus")
    d["blades"] = d.knives + d.daggers + d.swords
    d["other"] = d.total - d.blades - d.weapons - d.tools - d.ornaments
    d["label"] = ["%d--%d BC" % (a, b) for a, b in zip(d["from"], d.to)]
    d["pos"] = range(1, len(d) + 1)
    return d[["pos", "blades", "weapons", "tools", "ornaments", "other", "total"]]


if __name__ == "__main__":
    write_table(cyprus(), __file__, "cyprus")
    c = curve()
    write_table(c[c.year % 5 == 0], __file__, "curve")
