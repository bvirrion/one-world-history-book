"""Chardin's raw silk by province (bales)."""
from cited import load_cited
from figout import write_table


def silk():
    d = load_cited(__file__, "silk").drop(columns="ledger")
    d["order"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(silk(), __file__, "silk")
