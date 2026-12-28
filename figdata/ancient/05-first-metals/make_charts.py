"""Hardness of eight Early Bronze Age objects from south-east Spain, by metal and by the last step of the work."""
import pandas as pd
from cited import load_cited
from figout import write_table


def hardness():
    d = load_cited(__file__, "hardness")
    d["hv"] = pd.to_numeric(d.hv)
    d["row"] = range(len(d), 0, -1)
    return d[["object", "metal", "last", "hv", "row"]]


if __name__ == "__main__":
    d = hardness()
    write_table(d[d["last"] == "annealed"][["hv", "row"]], __file__, "annealed")
    write_table(d[d["last"] == "hammered"][["hv", "row"]], __file__, "hammered")
