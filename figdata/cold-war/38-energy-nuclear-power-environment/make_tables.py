"""Chapter 38: world energy use by source, 1950-1990; deaths per unit of electricity."""
from cited import load_cited
from figout import write_table


def energy():
    d = load_cited(__file__, "energy").drop(columns="ledger")
    return d


def deaths():
    d = load_cited(__file__, "deaths").drop(columns="ledger")
    d["pos"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(energy(), __file__, "energy")
    write_table(deaths(), __file__, "deaths")
