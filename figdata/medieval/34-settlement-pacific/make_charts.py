"""Chart of chapter 34: how many people Rapa Nui held at its fullest, by author, beside what visitors guessed."""
import pandas as pd
from cited import load_cited
from figout import write_table

ORDER = ["seen", "poor", "hunt", "vantilburg", "fischer", "diamond", "rich"]

if __name__ == "__main__":
    d = load_cited(__file__, "peak").set_index("who").loc[ORDER]
    t = pd.DataFrame({"y": range(1, 8), "low": d["low"].values, "high": d["high"].values})
    t["mid"] = (t["low"] + t["high"]) / 2
    t["half"] = (t["high"] - t["low"]) / 2
    write_table(t, __file__, "peak")
