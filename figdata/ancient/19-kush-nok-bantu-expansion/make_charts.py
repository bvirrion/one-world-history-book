"""Mean time of one step of the Bantu migration by habitat (Grollemund and others 2015)."""
from cited import load_cited
from figout import write_table


def steps():
    d = load_cited(__file__, "steps")
    d["y"] = range(len(d), 0, -1)
    d["years"] = d["years"].astype(float)
    return d[["step", "y", "years"]]


if __name__ == "__main__":
    write_table(steps(), __file__, "steps")
