"""Chapter 12 of Book 6: Snow's deaths per 10,000 houses; life expectancy in three countries."""
from cited import load_cited
from econdata import gapminder
from figout import write_table

if __name__ == "__main__":
    s = load_cited(__file__, "snow")
    s["rate"] = (s.deaths / s.houses * 10000).round(0).astype(int)
    s["n"] = range(1, len(s) + 1)
    write_table(s[["n", "rate"]], __file__, "snow")
    d = gapminder("lex", isos=["SWE", "FRA", "GBR"], since=1800, until=1913)
    p = d.pivot(index="year", columns="iso3", values="value").round(1).reset_index()
    p = p[["year", "SWE", "FRA", "GBR"]]
    write_table(p, __file__, "lex")
