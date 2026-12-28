"""Charts of chapter 29: slaves taken from Africa in the nineteenth century by route; slaves as a share of the people."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    r = load_cited(__file__, "routes")
    r = r.iloc[::-1].reset_index(drop=True)
    r["row"] = range(1, len(r) + 1)
    write_table(r[["row", "thousand"]], __file__, "routes")
    s = load_cited(__file__, "shares")
    s = s.iloc[::-1].reset_index(drop=True)
    s["row"] = range(1, len(s) + 1)
    s["extra"] = s["high"] - s["low"]
    write_table(s[["row", "low", "extra"]], __file__, "shares")
