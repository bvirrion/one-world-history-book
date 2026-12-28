"""Chapter 42 of Book 1: days the mail needed between London and Bombay (G. Clarke, 1921)."""
from cited import load_cited
from figout import write_table


def mail():
    d = load_cited(__file__, "mail")
    d["n"] = range(1, len(d) + 1)
    return d[["n", "year", "days"]]


if __name__ == "__main__":
    write_table(mail(), __file__, "mail")
