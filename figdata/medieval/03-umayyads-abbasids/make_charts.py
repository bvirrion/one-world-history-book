"""Chapter 3: cash revenue reaching the caliph, three lists (cited numbers)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "revenue").drop(columns=["ledger"])
    d.insert(0, "pos", range(1, len(d) + 1))
    write_table(d, __file__, "revenue")
