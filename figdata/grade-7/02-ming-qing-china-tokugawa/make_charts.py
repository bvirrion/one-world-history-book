"""Counted people of China and Japan, in millions."""
from cited import load_cited
from figout import write_table


def table(name):
    return load_cited(__file__, name).drop(columns="ledger")


if __name__ == "__main__":
    for n in ("china", "japan"):
        write_table(table(n), __file__, n)
