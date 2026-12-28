"""Chapter 21: spending of the National government (cited, China Year Book 1935) and GDP per person in China, Japan and India."""
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "budget")
    for c in ("military", "debt"):
        d[c] = d[c].astype(float)
    d["other"] = (100 - d.military - d.debt).round(1)
    assert (d.other > 0).all()
    write_table(d.drop(columns="ledger"), __file__, "budget")
    p = maddison(["CHN", "JPN", "IND"], since=1929, until=1938).pivot(index="year", columns="iso3", values="gdppc").reset_index()
    assert len(p) == 10 and p.notna().all().all()
    write_table(p, __file__, "gdppc")
