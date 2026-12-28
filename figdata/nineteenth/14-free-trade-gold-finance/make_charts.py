"""Chapter 14 of Book 6: exports over output, gold mined, prices, export of capital, long rates."""
import pandas as pd
from cited import load_cited
from econdata import jst
from figout import write_table

if __name__ == "__main__":
    d = jst(["GBR", "FRA", "USA", "JPN"], 1870, 1913)
    d["share"] = d.exports / d.gdp * 100
    x = d.pivot(index="year", columns="iso3", values="share").round(1).reset_index()
    write_table(x[["year", "GBR", "FRA", "USA"]], __file__, "exports")
    write_table(x.loc[x.JPN.notna(), ["year", "JPN"]], __file__, "exports-jpn")

    old = load_cited(__file__, "goldold").drop(columns="ledger")
    old["t"] = (old.oz * 31.1034768 / 1e6).round(1)
    # each average stands over its whole period: a step line
    ends = list(old.year.iloc[1:]) + [1881]
    steps = [r for y, e, t in zip(old.year, ends, old.t) for r in ((y, t), (e, t))]
    write_table(pd.DataFrame(steps, columns=["year", "t"]), __file__, "gold-old")
    g = load_cited(__file__, "gold")
    g["t"] = (g.total * 31.1034768 / 1e6).round(1)
    g["a"] = (pd.to_numeric(g.africa).fillna(0) * 31.1034768 / 1e6).round(1)
    write_table(g[["year", "t", "a"]], __file__, "gold")

    p = jst(["GBR", "USA", "DEU"], 1870, 1913).pivot(index="year", columns="iso3", values="cpi")
    p = (p / p.loc[1880] * 100).round(1).reset_index()
    write_table(p[["year", "GBR", "USA", "DEU"]], __file__, "prices")

    c = load_cited(__file__, "capital").drop(columns="ledger")
    c["home"] = (c.home / 1000).round(1)
    c["export"] = (c.export / 1000).round(1)
    write_table(c, __file__, "capital")

    r = jst(["GBR", "FRA", "ITA", "JPN", "USA"], 1870, 1913)
    r = r.pivot(index="year", columns="iso3", values="ltrate").round(2).reset_index()
    write_table(r[["year", "GBR", "FRA", "USA", "ITA", "JPN"]], __file__, "rates")
