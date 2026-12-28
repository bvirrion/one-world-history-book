"""Charts of chapter 39: revenue and debt of the Japanese state as shares of GDP (JST R6); income per person, Japan and China (Maddison)."""
from econdata import jst, maddison
from figout import write_table

if __name__ == "__main__":
    j = jst(["JPN"], since=1875, until=1903)
    j["revshare"] = 100 * j["revenue"] / j["gdp"]
    j["debtshare"] = 100 * j["debtgdp"]
    write_table(j[["year", "revshare", "debtshare"]], __file__, "state")
    for iso, name in (("JPN", "japan"), ("CHN", "china")):
        d = maddison([iso], since=1850, until=1913).dropna(subset=["gdppc"])
        write_table(d[["year", "gdppc"]], __file__, name)
