"""The six carved stelae of Aksum: height and weight (Poissonnier 2012, after Littmann 1913)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "stelae")
    d["order"] = range(1, len(d) + 1)
    write_table(d[["order", "height", "tonnes"]], __file__, "stelae")
