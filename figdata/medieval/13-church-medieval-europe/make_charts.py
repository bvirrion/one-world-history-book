"""Sentences in the register of the inquisitor Bernard Gui, as counted by H. C. Lea (1888)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    t = load_cited(__file__, "gui")
    t.insert(0, "y", range(len(t), 0, -1))
    write_table(t.drop(columns=["ledger", "outcome"]), __file__, "gui")
