"""How far in one hour (Leunig's average speeds, in kilometres) and how many days across the Atlantic."""
import pandas as pd
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    s = load_cited(__file__, "speed")
    s["km"] = (s["mph"].astype(float) * 1.609344).round(0)
    s["y"] = range(len(s), 0, -1)
    write_table(s[["y", "km"]], __file__, "speed")
    o = load_cited(__file__, "ocean")
    days = pd.to_numeric(o["days"]).fillna((pd.to_numeric(o["hours"]) + 0.5) / 24)
    write_table(pd.DataFrame({"y": range(len(o), 0, -1), "days": days.round(1)}), __file__, "ocean")
