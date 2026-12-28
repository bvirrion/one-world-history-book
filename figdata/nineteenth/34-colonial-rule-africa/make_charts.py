"""Charts of chapter 34: cocoa exports of the Gold Coast, 1901-1916 (Austin); income per person in three colonies (Maddison)."""
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    c = load_cited(__file__, "cocoa")
    c["row"] = range(1, len(c) + 1)
    write_table(c[["row", "tonnes"]], __file__, "cocoa")
    for iso in ("GHA", "NGA", "ZAF"):
        d = maddison([iso], since=1885).dropna(subset=["gdppc"])
        write_table(d[d.year <= 1913][["year", "gdppc"]], __file__, iso.lower())
