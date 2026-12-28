"""Shares computed from counts: executed per 100 tried, men per 100 accused (Levack's tables as printed by D. Luebke; Monter for Normandy)."""
import pandas as pd

from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    r = load_cited(__file__, "rates")
    r["share"] = (100 * r["executed"] / r["tried"]).round(0).astype(int)
    r = r.sort_values("share").reset_index(drop=True)
    assert r["share"].iloc[0] == 16 and r["share"].iloc[-1] == 88
    r["n"] = range(len(r))
    write_table(r[["n", "region", "share"]], __file__, "rates")
    s = load_cited(__file__, "sex")
    s["share"] = (100 * s["men"] / (s["men"] + s["women"])).round(0).astype(int)
    s = s.sort_values("share").reset_index(drop=True)
    s["n"] = range(len(s))
    write_table(s[["n", "region", "share"]], __file__, "sex")
    c = load_cited(__file__, "countries")
    assert int(c["tried"].sum()) == 43229 and int(c["deaths"].sum()) == 16333
    z = load_cited(__file__, "zeil")
    a, e = pd.to_datetime(z["arrested"]), pd.to_datetime(z["executed"])
    z["start"] = (a - pd.Timestamp("1626-10-01")).dt.days
    z["days"] = (e - a).dt.days
    assert len(z) == 15 and z["days"].min() == 2 and z["days"].max() == 221 and z["days"].median() == 35
    z["n"] = range(len(z) - 1, -1, -1)
    write_table(z[["n", "start", "days"]], __file__, "zeil")
