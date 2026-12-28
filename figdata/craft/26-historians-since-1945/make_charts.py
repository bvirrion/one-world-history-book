"""Charts of chapter 26: letters to Augsburg (Kreuze after Bauer) and heights of slaves (Steckel); and the sums printed in the chapter."""
from cited import load_cited
from figout import write_table


def letters():
    d = load_cited(__file__, "letters").drop(columns=["ledger"], errors="ignore")
    d["speed"] = (d["km"] / d["days"]).round(0)
    return d


def heights():
    d = load_cited(__file__, "heights").drop(columns=["ledger", "ages"], errors="ignore")
    d["x"] = [float(i) for i in range(1, len(d) + 1)]
    return d


def times(a, b, column="days"):
    d = letters().set_index("place")
    return round(d.loc[a, column] / d.loc[b, column], 1)


def order_share(shot=76_000, all_=270_000):
    return round(100 * shot / all_)


if __name__ == "__main__":
    write_table(letters(), __file__, "letters")
    write_table(heights(), __file__, "heights")
