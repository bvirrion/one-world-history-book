"""Charts of the chapter: energy per person (Wrigley), price of yarn (Baines), GDP per person (Maddison)."""
import pandas as pd
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    e = load_cited(__file__, "energy")
    out = pd.DataFrame({"decade": e.decade, "muscle": (e.people + e.animals) / 1000, "wood": e.wood / 1000,
                        "windwater": (e.wind + e.water) / 1000, "coal": e.coal / 1000})
    write_table(out, __file__, "energy")
    y = load_cited(__file__, "yarn")
    write_table(pd.DataFrame({"year": y.year, "shillings": y.shillings + y.pence / 12}), __file__, "yarn")
    for iso in ("GBR", "NLD", "FRA", "CHN"):
        d = maddison([iso], since=1700)
        d = d[(d.year <= 1850)].dropna(subset=["gdppc"])
        if iso != "CHN":
            d = d[d.year % 2 == 0]
        write_table(d[["year", "gdppc"]], __file__, "gdp_" + iso.lower())
