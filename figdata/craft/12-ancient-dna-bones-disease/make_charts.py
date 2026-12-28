"""Tables of Book 9, chapter 12: Altheim shares and the hair of Egtved, both cited."""
import pandas as pd
from cited import load_cited
from figout import write_table


def hair_steps(h):
    """Two points per piece of hair: distance from the root in cm, strontium ratio times 1000."""
    rows, at = [], 0.0
    for length, ratio in zip(h.length, h.ratio):
        rows += [(at, 1000 * ratio), (at + length, 1000 * ratio)]
        at += length
    return pd.DataFrame(rows, columns=["cm", "ratio"]).round(3)


def altheim(a):
    return a.assign(minus=a.share - a.low, plus=a.high - a.share)


def main():
    a = load_cited(__file__, "altheim").drop(columns=["ledger"]).astype(float)
    write_table(altheim(a), __file__, "altheim")
    h = load_cited(__file__, "hair").drop(columns=["ledger"]).astype(float)
    write_table(hair_steps(h), __file__, "hair")


if __name__ == "__main__":
    main()
