"""Tribute of the islands before and after the reassessment of 425/4 BC (Attic Inscriptions Online, OR 153)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "islands")
    assert len(d) == 12
    d.insert(0, "row", range(1, len(d) + 1))
    write_table(d.drop(columns="ledger"), __file__, "islands")
