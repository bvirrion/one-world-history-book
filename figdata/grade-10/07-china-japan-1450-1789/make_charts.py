"""Population of China (estimates and registers) and of Japan, in millions."""
from cited import load_cited
from figout import write_table

NAMES = ("estimates", "registers", "japan")


def table(name):
    return load_cited(__file__, name).drop(columns="ledger")


if __name__ == "__main__":
    for n in NAMES:
        write_table(table(n), __file__, n)
