"""Chapter 8 of Book 6: GDP per person, coal output and shares of world manufacturing of the followers."""
import pandas as pd
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    for iso in ("GBR", "BEL", "DEU", "FRA", "USA", "JPN"):
        d = maddison([iso], since=1820)
        d = d[(d.year <= 1913) & d.gdppc.notna()][["year", "gdppc"]].sort_values("year")
        write_table(d, __file__, "gdp_" + iso.lower())
    c = load_cited(__file__, "coal")
    c["year"] = c.period.str[:4].astype(int) + 2
    for k in ("uk", "fr", "de", "be"):
        d = c[["year", k]].rename(columns={k: "mt"})
        d = d[d.mt.astype(str).str.strip().isin(["", "nan"]) == False]  # noqa: E712 (no Belgian figure for 1820-4)
        write_table(pd.DataFrame({"year": d.year, "mt": d.mt.astype(float)}), __file__, "coal_" + k)
    s = load_cited(__file__, "shares")[["y1870", "y1913"]].astype(float)
    s.insert(0, "pos", range(len(s)))
    write_table(s, __file__, "shares")
