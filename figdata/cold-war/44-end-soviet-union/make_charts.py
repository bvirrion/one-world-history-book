"""Votes of 17 March 1991 (Soviet Union) and 1 December 1991 (Ukraine); output per person 1950 and 1991 (Maddison Project)."""
from cited import load_cited
from figout import write_table

SOVIET = ["tatarstan", "union", "russia", "ukraine", "leningrad", "moscow", "sverdlovsk"]
UKRAINE = ["lviv", "kiev", "ukraine", "kharkiv", "odessa", "donetsk", "luhansk", "sevastopol", "crimea"]
GDP = ["United States", "Japan", "France", "Germany", "Soviet Union", "Brazil", "China", "India"]


def table(name):
    return load_cited(__file__, name).drop(columns="ledger")


def ranked(name, key, order):
    """Rows in the order given, from top to bottom of the chart (rank 1 at the bottom)."""
    d = table(name).set_index(key).loc[order].reset_index()
    d["rank"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(ranked("votes", "place", SOVIET)[["rank", "yes"]], __file__, "votes")
    write_table(ranked("ukraine", "place", UKRAINE)[["rank", "yes"]], __file__, "ukraine")
    g = ranked("gdp", "state", GDP)
    g["a"], g["b"] = (g.y1950 / 1000).round(1), (g.y1991 / 1000).round(1)
    write_table(g[["rank", "a", "b"]], __file__, "gdp")
