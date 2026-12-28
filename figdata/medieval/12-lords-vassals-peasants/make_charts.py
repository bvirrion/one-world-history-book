"""People counted in Domesday Book by class (Ellis 1833), in thousands."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    t = load_cited(__file__, "domesday")
    t.insert(0, "y", range(len(t), 0, -1))
    t["thousand"] = (t["number"] / 1000).round(1)
    write_table(t.drop(columns=["ledger", "class", "number"]), __file__, "domesday")
