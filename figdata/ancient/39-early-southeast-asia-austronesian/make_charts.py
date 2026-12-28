"""Chapter 39: farmers and potters of the Austronesian expansion, first period in each group of islands (years BC, from years before 1950)."""
from cited import load_cited
from figout import write_table


def stages():
    d = load_cited(__file__, "stages")
    d["pos"] = range(1, len(d) + 1)
    d["start"] = -d.from_bc
    d["span"] = d.from_bc - d.to_bc
    return d


if __name__ == "__main__":
    write_table(stages()[["pos", "place", "start", "span"]], __file__, "stages")
