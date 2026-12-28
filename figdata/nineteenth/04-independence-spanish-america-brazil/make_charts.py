"""Chapter 4 of Book 6: loans raised in London 1822-1825; income per head 1790-1870 (Maddison Project 2023)."""
from cited import load_cited
from econdata import maddison
from figout import write_table


def loans():
    d = load_cited(__file__, "loans")
    d["nominal"] = d.nominal / 1e6
    d["realised"] = (d.realised / 1e6).round(3)
    d["row"] = range(1, len(d) + 1)
    return d[["row", "nominal", "realised"]]


def income(iso):
    d = maddison([iso], since=1790)
    d = d[(d.year <= 1870) & d.gdppc.notna()]
    return d[["year", "gdppc"]].round(0).reset_index(drop=True)


if __name__ == "__main__":
    write_table(loans(), __file__, "loans")
    for iso in ("MEX", "PER", "CHL"):
        write_table(income(iso), __file__, "gdp-" + iso.lower())
