"""Chapter 45 of Book 1: the languages of Austria in the count of 1900, millions of people (row of Book 6)."""
from cited import load_cited
from figout import write_table


def languages():
    d = load_cited(__file__, "languages")
    d["row"] = range(1, len(d) + 1)
    d["million"] = [round(float(x) / 1e6, 1) for x in d["people"]]
    return d[["row", "million"]]


if __name__ == "__main__":
    write_table(languages(), __file__, "languages")
