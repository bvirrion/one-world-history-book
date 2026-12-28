"""Registered households of the Song, millions."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "registers")
    d["millions"] = (d["households"].astype(float) / 1e6).round(1)
    d["row"] = range(1, len(d) + 1)
    write_table(d[["row", "year", "millions"]], __file__, "registers")
