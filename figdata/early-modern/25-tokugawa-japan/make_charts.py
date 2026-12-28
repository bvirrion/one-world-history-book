"""Population of Japan and the share living in towns of 10,000 or more (Bassino and others, tables 1 and 3)."""
from cited import load_cited
from figout import write_table

NAMES = ("population", "towns")


def table(name):
    return load_cited(__file__, name).drop(columns="ledger")


if __name__ == "__main__":
    for n in NAMES:
        write_table(table(n), __file__, n)
