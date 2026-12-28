"""Yields and output per farm worker of chapter 39, and seven estimates of what enclosure did to wheat yields."""
from cited import load_cited
from figout import write_table


def table(stem):
    return load_cited(__file__, stem).drop(columns=["ledger"])


def effect():
    t = table("effect")
    t["row"] = range(1, len(t) + 1)
    return t[["row", "rise"]]


if __name__ == "__main__":
    for stem in ("yields", "workers"):
        write_table(table(stem), __file__, stem)
    write_table(effect(), __file__, "effect")
