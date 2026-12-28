"""Chapter 21 of Book 2: shares of the world's steel, 1880 to 1907; price of aluminium before and after the electric process."""
from cited import load_cited
from figout import write_table


def shares():
    d = load_cited(__file__, "steel")
    for c in ("us", "gb", "de"):
        d[c + "s"] = (100 * d[c] / d.world).round(1)
    d["rest"] = (100 - d.uss - d.gbs - d.des).round(1)
    d["n"] = range(1, len(d) + 1)
    return d[["n", "uss", "des", "gbs", "rest"]]


def aluminium():
    d = load_cited(__file__, "aluminium")
    d["n"] = range(1, len(d) + 1)
    return d[["n", "shillings"]]


if __name__ == "__main__":
    write_table(shares(), __file__, "shares")
    write_table(aluminium(), __file__, "aluminium")
