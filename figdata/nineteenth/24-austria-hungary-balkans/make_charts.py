"""Chapter 24 of Book 6: reading by mother tongue in Hungary; income per head by region of Austria-Hungary in 1870 and 1910; three counts of the people of Macedonia."""
from cited import load_cited
from figout import write_table

GROUPS = ["bulgarians", "serbs", "greeks", "turks"]


def regions():
    d = load_cited(__file__, "regions")
    d["row"] = range(len(d), 0, -1)
    return d[["row", "region", "y1870", "y1910"]]


def literacy():
    d = load_cited(__file__, "literacy")
    d["row"] = range(1, len(d) + 1)
    return d[["row", "language", "y1880", "y1900"]]


def macedonia():
    """Shares of each count, per cent of its own total; 'others' is the rest."""
    d = load_cited(__file__, "macedonia")
    for g in GROUPS:
        d[g] = (100 * d[g].astype(float) / d["total"].astype(float)).round(1)
    d["others"] = (100 - d[GROUPS].sum(axis=1)).round(1)
    d["row"] = range(len(d), 0, -1)
    return d[["row", "count"] + GROUPS + ["others"]]


if __name__ == "__main__":
    write_table(literacy(), __file__, "literacy")
    write_table(regions(), __file__, "regions")
    write_table(macedonia(), __file__, "macedonia")
