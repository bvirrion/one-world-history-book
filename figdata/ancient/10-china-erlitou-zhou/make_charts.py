"""Contents of Fu Hao's tomb; proposed dates of the Zhou conquest."""
from cited import load_cited
from figout import write_table


def fuhao():
    d = load_cited(__file__, "fuhao")
    d["count"] = d["count"].astype(int)
    d["row"] = range(1, len(d) + 1)
    return d[["kind", "count", "row"]]


def conquest():
    d = load_cited(__file__, "conquest")
    d["year"] = -d.year.astype(int)
    d["row"] = range(len(d), 0, -1)
    return d[["proposal", "year", "row"]]


if __name__ == "__main__":
    write_table(fuhao(), __file__, "fuhao")
    write_table(conquest(), __file__, "conquest")
