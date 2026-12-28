"""Chapter 2 of Book 6: men killed and wounded in Napoleon's armies by year (Bodart 1916); French receipts, 1801-02 and 1811."""
from cited import load_cited
from figout import write_table


def losses():
    d = load_cited(__file__, "losses")
    d["killed_k"] = (d.killed / 1000).round(2)
    d["wounded_k"] = (d.wounded / 1000).round(2)
    return d[["year", "killed_k", "wounded_k"]]


def budget():
    d = load_cited(__file__, "budget")
    d["row"] = range(1, len(d) + 1)
    return d[["row", "y1802", "y1811"]]


if __name__ == "__main__":
    write_table(losses(), __file__, "losses")
    write_table(budget(), __file__, "budget")
