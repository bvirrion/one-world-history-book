"""People in the British colonies of the mainland, 1650-1770, and by region in 1770 (Historical Statistics, series Z 1-19)."""
from cited import load_cited
from figout import write_table


def growth():
    t = load_cited(__file__, "population").drop(columns="ledger")
    t["white"] = (t.total - t.black) / 1000
    t["blackk"] = t.black / 1000
    return t


def regions():
    t = load_cited(__file__, "regions").drop(columns="ledger")
    t["white"] = (t.total - t.black) / 1000
    t["blackk"] = t.black / 1000
    t["share"] = 100 * t.black / t.total
    t["y"] = [4, 3, 2, 1]
    return t


if __name__ == "__main__":
    write_table(growth()[["year", "white", "blackk"]], __file__, "growth")
    write_table(regions()[["y", "white", "blackk", "share"]], __file__, "regions")
