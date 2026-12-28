"""Chart of chapter 41: Egypt's cotton crop in four years (cited table)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "cotton")
    d["bales"] = d["bales"].astype(float) / 1000
    d["row"] = range(1, len(d) + 1)
    write_table(d[["row", "year", "bales"]], __file__, "cotton")
