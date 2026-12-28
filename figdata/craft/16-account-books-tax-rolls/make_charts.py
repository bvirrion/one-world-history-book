"""Charts of chapter 16: where the wheat of Cuxham went, 1316-17; taxpayers of 1381 in per cent of those of 1377, by county."""
from cited import load_cited
from figout import write_table


def wheat():
    d = load_cited(__file__, "wheat")
    d["row"] = range(len(d), 0, -1)
    return d[["row", "quarters"]]


def poll():
    d = load_cited(__file__, "poll")
    d["row"] = range(len(d), 0, -1)
    a, b = (d[c].astype(str).str.replace(",", "").astype(float) for c in ("y1377", "y1381"))
    d["percent"] = (100 * b / a).round(0)
    return d[["row", "percent"]]


if __name__ == "__main__":
    write_table(wheat(), __file__, "wheat")
    write_table(poll(), __file__, "poll")
