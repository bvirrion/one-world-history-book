"""Charts of chapter 6: cars allotted in 1932 (Lazarev and Gregory), output per head (Maddison), output per worker (van Ark)."""
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    write_table(load_cited(__file__, "cars1932").drop(columns="ledger"), __file__, "cars1932")
    write_table(load_cited(__file__, "worker").drop(columns="ledger"), __file__, "worker")
    d = maddison(["SUN", "ITA", "JPN", "KOR", "USA", "MEX"], since=1950, until=1991)
    write_table(d.pivot(index="year", columns="iso3", values="gdppc").reset_index(), __file__, "gdppc")
