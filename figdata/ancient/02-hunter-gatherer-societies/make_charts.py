"""Chart 1: life expectancy at birth of five forager peoples. Chart 2: share of skeletons with marks of a killing (both cited)."""
import pandas as pd
from cited import load_cited
from figout import write_table


def life():
    d = load_cited(__file__, "life")
    d["e0"] = pd.to_numeric(d.e0)
    d["pos"] = range(1, len(d) + 1)
    return d[["e0", "pos"]]


def wounds():
    d = load_cited(__file__, "wounds")
    d["share"] = (100 * pd.to_numeric(d.victims) / pd.to_numeric(d.skeletons)).round(1)
    d["pos"] = range(1, len(d) + 1)
    return d[["share", "pos"]]


if __name__ == "__main__":
    write_table(life(), __file__, "life")
    write_table(wounds(), __file__, "wounds")
