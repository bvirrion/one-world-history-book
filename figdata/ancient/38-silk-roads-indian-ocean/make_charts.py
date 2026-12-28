"""Chapter 38: Rome's yearly revenue from the Red Sea trade, and people of the world about AD 1: estimates by author."""
from cited import load_cited
from figout import write_table


def estimates(name):
    d = load_cited(__file__, name)
    d["pos"] = range(1, len(d) + 1)
    d["span"] = d.high - d.low
    return d


if __name__ == "__main__":
    for n in ("customs", "people"):
        write_table(estimates(n)[["pos", "author", "low", "high", "span"]], __file__, n)
