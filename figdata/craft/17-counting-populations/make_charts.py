"""Charts of chapter 17: people of England 1086-1450 with the ranges of two years; ages reported in Louisiana and Massachusetts, 1880."""
from cited import load_cited
from figout import write_table


def england():
    return load_cited(__file__, "england")[["year", "million"]]


def span():
    d = load_cited(__file__, "range")
    lo, hi = d["low"].astype(float), d["high"].astype(float)
    d["mid"], d["half"] = ((lo + hi) / 2).round(3), ((hi - lo) / 2).round(3)
    return d[["year", "mid", "half"]]


def ages():
    d = load_cited(__file__, "ages")
    for c in ("la", "ma"):
        v = d[c].astype(float)
        d[c + "_share"] = (1000 * v / v.sum()).round(1)
    return d[["age", "la_share", "ma_share"]]


if __name__ == "__main__":
    write_table(england(), __file__, "england")
    write_table(span(), __file__, "range")
    write_table(ages(), __file__, "ages")
