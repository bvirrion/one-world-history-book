"""Charts of chapter 37: people in New Zealand (cited table); income per person, Australia, New Zealand, Britain (Maddison)."""
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    c = load_cited(__file__, "people")
    c["thousand"] = c["people"].astype(float) / 1000
    for g in ("settlers", "maori"):
        write_table(c[c.group == g][["year", "thousand"]], __file__, g)
    d = maddison(["AUS", "NZL", "GBR"], since=1850, until=1913).dropna(subset=["gdppc"])
    for iso in ("AUS", "NZL", "GBR"):
        write_table(d[d.iso3 == iso][["year", "gdppc"]], __file__, iso.lower())
