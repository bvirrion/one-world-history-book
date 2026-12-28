"""People killed at Delhi in March 1739, according to six texts."""
from cited import load_cited
from figout import write_table


def killed():
    d = load_cited(__file__, "killed").drop(columns="ledger")
    d["thousands"] = d["killed"] / 1000
    d["order"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(killed(), __file__, "killed")
