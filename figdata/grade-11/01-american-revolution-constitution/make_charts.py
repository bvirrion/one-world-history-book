"""Share of slaves among the people of ten states at the census of 1790."""
from cited import load_cited
from figout import write_table


def num(s):
    return s.astype(str).str.replace(",", "").astype(int)


def shares():
    t = load_cited(__file__, "states1790")
    t["people"], t["slaves"] = num(t.people), num(t.slaves)
    t["share"] = (100 * t.slaves / t.people).round(1)
    t["counted"] = t.people - t.slaves + 3 * t.slaves / 5
    t["y"] = range(len(t), 0, -1)
    return t


if __name__ == "__main__":
    write_table(shares()[["y", "share"]], __file__, "slaves1790")
