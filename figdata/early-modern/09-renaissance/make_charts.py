"""Prices of single works, in gold florins, from Etro (2018) and the Tornabuoni contract: src/works.csv."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "works").sort_values("florins").reset_index(drop=True)
    d["row"] = range(1, len(d) + 1)
    write_table(d[["row", "florins"]], __file__, "works")
