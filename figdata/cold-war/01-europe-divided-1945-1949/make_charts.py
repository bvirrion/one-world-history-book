"""Charts of chapter 1: GDP per person 1938-1951 (Maddison) and United States credits and grants 1945-1949 (FRUS table)."""
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    d = maddison(["DEU", "FRA", "GBR", "ITA", "SUN"], since=1938, until=1951)
    w = d.pivot(index="year", columns="iso3", values="gdppc").reset_index()
    write_table(w, __file__, "gdppc")
    a = load_cited(__file__, "us_aid")
    a["row"] = range(len(a), 0, -1)
    write_table(a.drop(columns="ledger")[["row", "country", "credits", "grants"]], __file__, "us_aid")
