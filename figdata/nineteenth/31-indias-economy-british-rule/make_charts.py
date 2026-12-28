"""Charts of chapter 31: cloth used in India; railway miles; GDP per person (Maddison)."""
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    c = load_cited(__file__, "cloth")
    c["row"] = range(1, len(c) + 1)
    write_table(c[["row", "home", "imported"]], __file__, "cloth")
    r = load_cited(__file__, "rail")
    r["km"] = (r["miles"] * 1.609344 / 1000).round(2)
    r["row"] = range(1, len(r) + 1)
    write_table(r[["row", "km"]], __file__, "rail")
    for iso, since in (("IND", 1800), ("JPN", 1820), ("IDN", 1820)):
        d = maddison([iso], since=since)
        d = d[d.year <= 1913].dropna(subset=["gdppc"])
        write_table(d[d.year < 1884][["year", "gdppc"]], __file__, "early_" + iso.lower())
        write_table(d[d.year >= 1884][["year", "gdppc"]], __file__, "late_" + iso.lower())
