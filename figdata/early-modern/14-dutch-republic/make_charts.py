"""Income per person in four countries, ten-year averages (Maddison); prices of East India Company shares at Amsterdam (Petram 2011, app. A)."""
import pandas as pd
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    d = maddison(["NLD", "GBR", "FRA", "ESP"], 1500, 1799)
    p = d.pivot(index="year", columns="iso3", values="gdppc")
    p = p.groupby((p.index // 10) * 10).mean().round(0)
    assert p.notna().all().all() and len(p) == 30
    p.index = p.index + 5
    write_table(p.reset_index().rename(columns={"year": "mid"}), __file__, "income")
    s = load_cited(__file__, "shares")
    assert s["price"].min() > 100 and s["time"].is_monotonic_increasing
    write_table(s[["time", "price"]], __file__, "shares")
