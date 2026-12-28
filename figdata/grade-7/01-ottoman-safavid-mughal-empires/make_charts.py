"""Janissaries on the pay rolls in three years."""
from cited import load_cited
from figout import write_table


def janissaries():
    d = load_cited(__file__, "janissaries")
    d["row"] = range(1, len(d) + 1)
    return d[["row", "men"]]


if __name__ == "__main__":
    write_table(janissaries(), __file__, "janissaries")
