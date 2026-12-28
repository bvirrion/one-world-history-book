"""Chapter 9 of Book 6: steel output, price of steel rails, crude oil output of the United States (EB 1911)."""
from cited import load_cited
from figout import write_table

LONG_TON = 1.0160469  # tonnes
BARREL = 0.158987  # cubic metres (42 American gallons)

if __name__ == "__main__":
    s = load_cited(__file__, "steel")[["year", "us", "gb", "de"]].astype(float)
    s[["us", "gb", "de"]] = (s[["us", "gb", "de"]] * LONG_TON / 1000).round(2)
    s["year"] = s.year.astype(int)
    write_table(s, __file__, "steel")
    r = load_cited(__file__, "rails")[["year", "usd"]].astype(float)
    r["year"] = r.year.astype(int)
    write_table(r, __file__, "rails")
    o = load_cited(__file__, "oil")[["year", "barrels"]].astype(float)
    o["year"] = o.year.astype(int)
    o["mbarrels"] = o.barrels / 1e6
    write_table(o[["year", "mbarrels"]], __file__, "oil")
