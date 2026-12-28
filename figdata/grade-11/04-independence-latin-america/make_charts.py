"""Chapter 18 of Book 2: exports of Haiti 1789, 1801, 1826 (Mackenzie 1830); income per head 1800-1870 (Maddison Project 2023)."""
from cited import load_cited
from econdata import maddison
from figout import write_table

POUND_KG = 0.48951          # the French pound (poids de marc)


def exports():
    d = load_cited(__file__, "exports")
    d["kind"] = d["product"].str.replace("clayed ", "").str.replace("raw ", "")
    t = (d.groupby(["year", "kind"]).pounds.sum().unstack() * POUND_KG / 1e6).round(2).reset_index()
    t["row"] = range(1, len(t) + 1)
    return t[["row", "year", "sugar", "coffee"]]


def income(iso):
    d = maddison([iso], since=1800)
    d = d[(d.year <= 1870) & d.gdppc.notna()]
    return d[["year", "gdppc"]].round(0).reset_index(drop=True)


if __name__ == "__main__":
    write_table(exports(), __file__, "exports")
    for iso in ("MEX", "PER", "CHL"):
        write_table(income(iso), __file__, "gdp-" + iso.lower())
