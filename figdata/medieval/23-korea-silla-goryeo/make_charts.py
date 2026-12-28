"""Charts of chapter 23: rooms allowed by rank in 834 (Samguk sagi 33) and the people of one Silla village by age group."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "houses").drop(columns="ledger")
    d["row"] = range(len(d))
    write_table(d[["row", "feet"]], __file__, "houses")
    v = load_cited(__file__, "village").drop(columns="ledger")
    v["row"] = range(len(v))
    write_table(v[["row", "men", "women"]], __file__, "village")
