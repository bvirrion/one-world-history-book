"""Chapter 44 of Book 6: naval spending 1903-1912 and military burden 1870-1913."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    write_table(load_cited(__file__, "navy").drop(columns="ledger"), __file__, "navy")
    b = load_cited(__file__, "burden")
    b["pos"] = range(1, len(b) + 1)
    write_table(b[["pos", "burden"]], __file__, "burden")
