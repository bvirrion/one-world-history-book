"""Chapter 33: people on the registers of the Han, as printed in the Book of Han and the notes to the Book of Later Han."""
from cited import load_cited
from figout import write_table


def registered():
    d = load_cited(__file__, "registered")
    d["millions"] = (d.people / 1e6).round(1)
    return d


if __name__ == "__main__":
    write_table(registered()[["year", "millions"]], __file__, "registered")
