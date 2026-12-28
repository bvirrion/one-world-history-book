"""Recorded Jewish immigration into Palestine, 1921-1936 (Palestine Royal Commission, 1937, chapter X)."""
from cited import load_cited
from figout import write_table


def immigration():
    d = load_cited(__file__, "immigration")
    return d.assign(thousand=d.jews / 1000)[["year", "jews", "thousand"]]


if __name__ == "__main__":
    write_table(immigration()[["year", "thousand"]], __file__, "immigration")
