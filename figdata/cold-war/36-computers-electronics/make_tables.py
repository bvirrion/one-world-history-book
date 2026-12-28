"""Chapter 36: parts on one chip (Computer History Museum); computers at work in the United States, 1989 (Bureau of the Census); RYAD output (CIA, 1977)."""
from cited import load_cited
from figout import write_table


def chips(kind):
    d = load_cited(__file__, "chips")
    return d[d.kind == kind][["year", "parts"]].reset_index(drop=True)


def work():
    d = load_cited(__file__, "work").drop(columns="ledger")
    d["pos"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(chips("memory"), __file__, "memory")
    write_table(chips("processor"), __file__, "processor")
    write_table(work(), __file__, "work")
