"""Chart of chapter 24: ranges for the population of Japan about 730, 950 and 1150 (Farris 2009, open access)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "population").drop(columns="ledger")
    d["row"] = range(len(d))
    d["gap"] = (d.high - d.low).round(1)
    write_table(d[["row", "year", "low", "gap", "high"]], __file__, "population")
