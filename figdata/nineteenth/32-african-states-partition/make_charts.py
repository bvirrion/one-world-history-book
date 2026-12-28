"""Chart of chapter 32: the trade of Kano in 1851, in million cowries a year, after Barth."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    k = load_cited(__file__, "kano")
    k["row"] = [8, 7, 4, 3, 2, 1, 6, 5]
    k["kind"] = ["out", "slaves", "in", "in", "in", "in", "out", "out"]
    for kind in ("out", "slaves", "in"):
        write_table(k[k.kind == kind][["row", "value"]], __file__, "kano_" + kind)
