"""Registered and estimated population of China; prices of rice and land in silver (von Glahn's Table 3)."""
from cited import load_cited
from figout import write_table

NAMES = ("registers", "men", "estimates", "prices")


def table(name):
    return load_cited(__file__, name).drop(columns="ledger")


if __name__ == "__main__":
    for n in NAMES:
        write_table(table(n), __file__, n)
