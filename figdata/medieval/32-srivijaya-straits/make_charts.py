"""Charts of chapter 32: embassies of Sanfoqi in the Song History; ceramics recovered from the Belitung wreck."""
import pandas as pd
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "missions")
    d["mid"] = d["start"] + 15
    write_table(d[["mid", "n"]], __file__, "missions")
    c = load_cited(__file__, "cargo").set_index("kind")["pieces"]
    rows = [c["bowls"], c["changsha"] - c["bowls"], c["green"], c["white"], c["splashed"]]
    write_table(pd.DataFrame({"y": [5, 4, 3, 2, 1], "pieces": rows}), __file__, "cargo")
