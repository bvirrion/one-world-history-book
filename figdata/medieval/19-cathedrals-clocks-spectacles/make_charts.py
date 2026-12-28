"""Height of the vault in metres against the year in which the building was begun."""
from cited import load_cited
from figout import write_table

FOOT = 0.3048

if __name__ == "__main__":
    r = load_cited(__file__, "vaults")
    r["metres"] = (r["feet"] * FOOT).round(1)
    write_table(r.drop(columns=["ledger"]), __file__, "vaults")
