"""Proposed dates of the destructions; pieces of the main cargo of the Uluburun ship."""
from cited import load_cited
from figout import write_table


def destructions():
    d = load_cited(__file__, "destructions").astype({"early": float, "late": float})
    d["mid"] = -(d.early + d.late) / 2
    d["half"] = (d.early - d.late) / 2
    d["row"] = range(len(d), 0, -1)
    return d[["place", "mid", "half", "row"]]


def cargo():
    d = load_cited(__file__, "cargo")
    d["row"] = range(len(d), 0, -1)
    return d[["kind", "number", "row"]]


if __name__ == "__main__":
    write_table(destructions(), __file__, "destructions")
    write_table(cargo(), __file__, "cargo")
