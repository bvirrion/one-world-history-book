"""Chapter 14: people the kings of Assyria say they carried off, by campaign (cited numbers, claims)."""
from cited import load_cited
from figout import write_table


def deported():
    d = load_cited(__file__, "deported")
    d["pos"] = range(1, len(d) + 1)
    d["thousands"] = d.people / 1000
    for i, k in enumerate(["Tiglath-pileser III", "Sargon II", "Sennacherib"], 1):
        d["k%d" % i] = d.thousands.where(d.king == k, 0)
    return d[["pos", "k1", "k2", "k3", "people"]]


if __name__ == "__main__":
    write_table(deported(), __file__, "deported")
