"""Chapter 39: adults in the Netherlands who belong to no church, 1930-1990."""
from cited import load_cited
from figout import write_table


def nochurch():
    return load_cited(__file__, "nochurch").drop(columns="ledger")


def africa():
    d = load_cited(__file__, "africa").drop(columns="ledger")
    d["pos"] = [2, 1]
    return d


if __name__ == "__main__":
    write_table(nochurch(), __file__, "nochurch")
    write_table(africa(), __file__, "africa")
