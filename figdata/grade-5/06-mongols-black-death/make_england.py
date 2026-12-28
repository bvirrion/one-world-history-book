"""People of England, millions, estimates of Broadberry and others."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "england")
    d["row"] = range(1, len(d) + 1)
    write_table(d[["row", "year", "millions"]], __file__, "england")
