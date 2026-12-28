"""Two charts of cited numbers: where Charlemagne spent Christmas, and the price of arms in the Ribuarian law."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    c = load_cited(__file__, "christmas")
    c.insert(0, "x", range(1, len(c) + 1))
    write_table(c.drop(columns=["ledger", "decade"]), __file__, "christmas")
    a = load_cited(__file__, "arms")
    a.insert(0, "y", range(1, len(a) + 1))
    write_table(a.drop(columns=["ledger", "item"]), __file__, "arms")
