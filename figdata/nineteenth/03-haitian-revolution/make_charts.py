"""Chapter 3 of Book 6: exports of sugar and coffee, 1789, 1801, 1826 (Mackenzie 1830), in thousands of tonnes."""
from cited import load_cited
from figout import write_table

POUND_KG = 0.48951          # the French pound (poids de marc)


def exports():
    d = load_cited(__file__, "exports")
    d["kind"] = d["product"].str.replace("clayed ", "").str.replace("raw ", "")
    t = d.groupby(["year", "kind"]).pounds.sum().unstack() * POUND_KG / 1e6
    t = t.round(2).reset_index()
    t["row"] = range(1, len(t) + 1)
    return t[["row", "year", "sugar", "coffee"]]


if __name__ == "__main__":
    write_table(exports(), __file__, "exports")
