"""Charts of chapter 24: Tylor's customs, grain reserves of two states, output per head in the two halves of Korea."""
from cited import load_cited
from econdata import maddison
from figout import write_table

KOKU = 180.4  # litres


def tylor():
    d = load_cited(__file__, "tylor").drop(columns=["ledger"], errors="ignore")
    d["x"] = [1.0, 2.0]
    return d


def expected(cases, group, peoples=350):
    """Peoples that would have both customs by chance."""
    return round(cases * group / peoples, 1)


def grain(name):
    d = load_cited(__file__, f"grain_{name}").drop(columns=["ledger"], errors="ignore")
    d["litres"] = (d["koku"] * KOKU).round(1)
    return d[["year", "litres"]]


def korea(code, first, last):
    d = maddison([code], since=1911)
    d = d[(d["year"] >= first) & (d["year"] <= last)].dropna(subset=["gdppc"])
    return d[["year", "gdppc"]].round(0)


def rail():
    return round(7638 / 51.7), round(3000 * 1.609 / 437)


if __name__ == "__main__":
    write_table(tylor(), __file__, "tylor")
    write_table(grain("china"), __file__, "grain_china")
    write_table(grain("japan"), __file__, "grain_japan")
    write_table(korea("PRK", 1911, 1943), __file__, "north1")
    write_table(korea("PRK", 1990, 1991), __file__, "north2")
    write_table(korea("KOR", 1911, 1943), __file__, "south1")
    write_table(korea("KOR", 1950, 1991), __file__, "south2")
