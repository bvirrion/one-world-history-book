"""Charts of chapter 31: duties on imports at three ports; gold paid for a load of pepper in Cochin, Cairo and Alexandria."""
import pandas as pd
from cited import load_cited
from figout import write_table

COIN_COCHIN_G = 1.1 * 0.375      # 1.1 fen, a fen being 0.375 g (med:jin-gram)
DINAR_G = 3.5                    # a dinar counted like a ducat or florin (med:florin); an old full dinar weighed 4.25 g

if __name__ == "__main__":
    d = load_cited(__file__, "duties").drop(columns=["ledger"], errors="ignore")
    d["y"] = range(len(d), 0, -1)
    write_table(d[["y", "percent"]], __file__, "duties")
    p = load_cited(__file__, "pepper")
    rows = [("Cochin", 100 * COIN_COCHIN_G)] + [(a, b * DINAR_G) for a, b in zip(p["place"], p["price"])]
    q = pd.DataFrame({"y": range(4, 0, -1), "gold": [round(x[1]) for x in rows]})
    write_table(q, __file__, "pepper")
