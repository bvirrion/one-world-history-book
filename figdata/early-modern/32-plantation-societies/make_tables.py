"""Sugar made on the Atlantic islands and in Brazil, thousands of arrobas (Magalhaes 2009)."""
from cited import load_cited
from figout import write_table


def sugar():
    d = load_cited(__file__, "sugar").drop(columns=["ledger"])
    d["i"] = range(1, len(d) + 1)
    return d


if __name__ == "__main__":
    write_table(sugar()[["i", "year", "thousand"]], __file__, "sugar")
