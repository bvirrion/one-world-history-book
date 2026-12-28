"""Chapter 44: estimates of the population of Teotihuacan; land under water in the Moche valley (Billman 2002)."""
from cited import load_cited
from figout import write_table


def population():
    d = load_cited(__file__, "population")
    d["pos"] = range(1, len(d) + 1)
    d["lo"] = d.low / 1000
    d["span"] = (d.high - d.low) / 1000
    return d


def irrigation():
    d = load_cited(__file__, "irrigation")
    d["pos"] = range(1, len(d) + 1)
    d["ha"] = (d.low_ha + d.high_ha) / 2
    return d


if __name__ == "__main__":
    p = population()
    write_table(p[["pos", "lo", "span"]], __file__, "population")
    b = load_cited(__file__, "best")
    b["pos"] = [1, 3]                                # the rows of population.csv these two belong to
    b["mid"] = b.best / 1000
    write_table(b[["pos", "mid"]], __file__, "best")
    write_table(irrigation()[["pos", "ha"]], __file__, "irrigation")
