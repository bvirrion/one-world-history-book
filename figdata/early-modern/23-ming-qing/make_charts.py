"""Cost of Qianlong's wars in millions of taels, from the Draft History of Qing, chapter 125."""
from cited import load_cited
from figout import write_table


def wars():
    d = load_cited(__file__, "wars").drop(columns="ledger")
    d["order"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(wars(), __file__, "wars")
