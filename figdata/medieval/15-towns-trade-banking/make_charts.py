"""Income of the commune of Florence about 1338 (Villani, Cronica XI 92): eight of the taxes he lists."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    r = load_cited(__file__, "revenue")
    r.insert(0, "y", range(1, len(r) + 1))
    r["florins"] = r["florins"] / 1000
    write_table(r.drop(columns=["ledger", "item"]), __file__, "revenue")
