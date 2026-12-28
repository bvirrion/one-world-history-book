"""Estimates of the people of the Americas in 1492, and the food energy of a hectare by crop."""
from cited import load_cited
from figout import write_table


def americas():
    d = load_cited(__file__, "americas").drop(columns=["ledger", "author"])
    d["row"] = range(len(d), 0, -1)
    d["plus"] = (d.high - d.low).round(1)
    return d


def koch():
    d = load_cited(__file__, "koch").drop(columns=["ledger", "author"])
    d["row"] = 2
    return d


def calories(world=None):
    d = load_cited(__file__, "calories").drop(columns=["ledger", "crop"])
    d["row"] = range(len(d), 0, -1)
    if world:
        d = d[d.world == world]
    return d.drop(columns=["world"])


if __name__ == "__main__":
    write_table(americas(), __file__, "americas")
    write_table(koch(), __file__, "koch")
    write_table(calories("new"), __file__, "calories-new")
    write_table(calories("old"), __file__, "calories-old")
