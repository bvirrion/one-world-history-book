"""Chart of chapter 42: pupils of the new schools of China, 1903-1916 (cited table)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "pupils")
    d["millions"] = d["pupils"].astype(float) / 1e6
    write_table(d[["year", "millions"]], __file__, "pupils")
