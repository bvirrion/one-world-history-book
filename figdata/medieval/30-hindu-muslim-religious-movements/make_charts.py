"""Charts of chapter 30: Eaton's 80 desecrated temples and the dated mosques of Bengal, by half-century."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    for name in ("temples", "mosques"):
        d = load_cited(__file__, name)
        d["mid"] = (d["from"] // 50) * 50 + 25
        write_table(d.drop(columns=["ledger"], errors="ignore"), __file__, name)
