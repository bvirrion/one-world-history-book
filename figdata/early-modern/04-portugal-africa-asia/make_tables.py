"""India run by decade: ships out and back; pepper a year in thousand quintals."""
from cited import load_cited
from figout import write_table


def ships():
    d = load_cited(__file__, "ships").drop(columns=["ledger"])
    d["share"] = (100 * d.back / d.out).round(0)
    return d


def pepper():
    d = load_cited(__file__, "pepper").drop(columns=["ledger"])
    d["thousand"] = (d.quintals / 1000).round(1)
    d["tonnes"] = (d.quintals * 0.0514).round(0)
    return d


if __name__ == "__main__":
    write_table(ships(), __file__, "ships")
    write_table(pepper(), __file__, "pepper")
