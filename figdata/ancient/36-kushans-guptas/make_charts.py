"""Chapter 36: gold in the coins of the Gupta kings: share, grams of gold, grams of other metal (Tandon 2025)."""
from cited import load_cited
from figout import write_table


def gold():
    d = load_cited(__file__, "gold")
    d["other"] = (d.grams / (d.percent / 100) - d.grams).round(2)
    d["pos"] = range(1, len(d) + 1)
    return d


if __name__ == "__main__":
    write_table(gold()[["pos", "king", "percent", "grams", "other", "coins"]], __file__, "gold")
