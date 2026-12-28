"""Chapter 22: price of raw silk and spending on army and navy (cited, Japan Year Books), GDP per person."""
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    for name in ("silk", "forces"):
        write_table(load_cited(__file__, name).drop(columns="ledger"), __file__, name)
    p = maddison(["JPN", "KOR", "TWN"], since=1911, until=1938).pivot(index="year", columns="iso3", values="gdppc").reset_index()
    assert p.notna().all().all()
    write_table(p, __file__, "gdppc")
