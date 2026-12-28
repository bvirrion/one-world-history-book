"""Five slave trades between about 1500 and 1800, lowest and highest estimate used in Book 5, in millions."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    t = load_cited(__file__, "ranges")
    t["width"] = (t["high"] - t["low"]).clip(lower=0.12).round(2)      # a single estimate is drawn as a thin mark
    t.insert(0, "row", range(len(t), 0, -1))
    write_table(t[["row", "low", "width"]], __file__, "ranges")
