"""Payments to Danish armies named in the Anglo-Saxon Chronicle, 991-1018, in thousands of pounds."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    t = load_cited(__file__, "tribute")
    t["thousand"] = t["pounds"] / 1000
    t.insert(0, "x", range(1, len(t) + 1))
    write_table(t.drop(columns=["ledger", "pounds"]), __file__, "tribute")
