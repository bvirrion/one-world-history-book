"""Tables of chapter 40: Halley's and Graunt's tables of survival, and the share of people killed by plague."""
from cited import load_cited
from figout import write_table


def table(stem):
    return load_cited(__file__, stem).drop(columns=["ledger"])


def survival(stem):
    """People still alive out of 1,000; Graunt counted out of 100."""
    t = table(stem)
    t["alive"] = t["alive"] * 1000 / t["alive"].iloc[0]
    return t


def plague():
    t = table("plague")
    t["row"] = range(1, len(t) + 1)
    t["width"] = t["high"] - t["low"]
    return t[["row", "low", "high", "width"]]


if __name__ == "__main__":
    write_table(survival("halley"), __file__, "halley")
    write_table(survival("graunt"), __file__, "graunt")
    write_table(plague(), __file__, "plague")
