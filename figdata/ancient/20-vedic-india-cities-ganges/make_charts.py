"""Circuits of the ramparts of early cities on the Ganges plain, measured by A. Cunningham in 1861-65, in kilometres."""
from cited import load_cited
from figout import write_table


def walls():
    d = load_cited(__file__, "walls")
    d["y"] = range(len(d), 0, -1)
    d["km"] = (d["feet"].astype(float) * 0.3048 / 1000).round(1)
    return d[["city", "y", "km"]]


if __name__ == "__main__":
    write_table(walls(), __file__, "walls")
