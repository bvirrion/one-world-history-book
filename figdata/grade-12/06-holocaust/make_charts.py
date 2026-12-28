"""Share of the Jews of a country who were murdered (US Holocaust Memorial Museum, rows of Book 7)."""
from cited import load_cited
from figout import write_table


def share():
    d = load_cited(__file__, "share").drop(columns="ledger")
    d["share"], d["high"] = d["share"].astype(float), d["high"].astype(float)
    d["more"] = d.high - d.share
    d["rest"] = 100 - d.high
    d["pos"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(share(), __file__, "share")
