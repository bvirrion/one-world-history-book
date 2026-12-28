"""Chapter 18 of Book 6: children per woman (Gapminder) and women's occupations in 1901."""
from cited import load_cited
from econdata import gapminder
from figout import write_table

if __name__ == "__main__":
    j = load_cited(__file__, "jobs")
    j["pos"] = range(1, len(j) + 1)
    write_table(j[["pos", "thousands"]], __file__, "jobs")
    d = gapminder("children_per_woman_total_fertility", isos=["FRA", "GBR", "SWE", "USA"], since=1800, until=1914)
    for iso in ("FRA", "GBR", "SWE", "USA"):
        x = d.loc[(d.iso3 == iso) & ((d.year % 2 == 0)), ["year", "value"]].sort_values("year")
        write_table(x, __file__, f"births-{iso.lower()}")
    t = load_cited(__file__, "turnout").drop(columns="ledger")
    t["men"] = (100 * t.men_voted / t.men_roll).round(1)
    t["women"] = (100 * t.women_voted / t.women_roll).round(1)
    write_table(t[["year", "men", "women"]], __file__, "turnout")
