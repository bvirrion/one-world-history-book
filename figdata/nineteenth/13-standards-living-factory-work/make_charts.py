"""Chapter 13 of Book 6: two series of British real wages, the young in cotton mills, real wages 1870-1913."""
from cited import load_cited
from econdata import jst
from figout import write_table

if __name__ == "__main__":
    w = load_cited(__file__, "clark").drop(columns="ledger")
    w["allen"] = load_cited(__file__, "allen").allen
    w["mid"] = w.decade.str[:4].astype(int) + 5
    for c in ("craftsmen", "helpers", "allen"):
        w[c + "_i"] = (w[c] / w[c].iloc[0] * 100).round(1)
    w["clark_i"] = ((w.craftsmen + w.helpers) / (w.craftsmen + w.helpers).iloc[0] * 100).round(1)
    write_table(w[["mid", "craftsmen_i", "helpers_i", "clark_i", "allen_i"]], __file__, "wages")
    y = load_cited(__file__, "young")
    y["n"] = range(1, len(y) + 1)
    write_table(y[["n", "first", "last"]], __file__, "young")
    d = jst(["GBR", "DEU", "FRA", "USA", "SWE"], 1870, 1913)
    d["rw"] = d.wage / d.cpi
    p = d.pivot(index="year", columns="iso3", values="rw")
    p = (p / p.loc[1870] * 100).round(1).reset_index()
    write_table(p[["year", "GBR", "DEU", "FRA", "USA", "SWE"]], __file__, "after")
