"""Charts of chapter 40: debt and revenue of the Japanese state (JST R6); military dead of the two wars (cited table)."""
from cited import load_cited
from econdata import jst
from figout import write_table

if __name__ == "__main__":
    j = jst(["JPN"], since=1890, until=1914)
    j["revshare"] = 100 * j["revenue"] / j["gdp"]
    j["debt"] = 100 * j["debtgdp"]
    write_table(j[["year", "debt", "revshare"]], __file__, "state")
    d = load_cited(__file__, "dead")
    d["row"] = [3, 2, 1]
    for c in ("killed", "wounds", "disease"):
        d[c] = d[c].replace("", 0).fillna(0).astype(float) / 1000
    write_table(d[["row", "killed", "wounds", "disease"]], __file__, "dead")
