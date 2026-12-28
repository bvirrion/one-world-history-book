"""Chapter 16: mean barley prices in Babylonia; interest rates turned into per cent a year (cited tables)."""
import pandas as pd
from cited import load_cited
from figout import write_table


def barley():
    d = load_cited(__file__, "barley")
    d["pos"] = range(1, len(d) + 1)
    d["low"] = d["mean"] - d.sd
    d["span"] = 2 * d.sd
    return d


def interest():
    """Contracts state shekels a year on a mina of 60 shekels; the Arthashastra states per cent a month."""
    d = load_cited(__file__, "interest")
    num = d[["shekels", "percent", "permonth"]].apply(pd.to_numeric, errors="coerce")
    d["rate"] = num.percent.fillna(num.shekels / 60 * 100).fillna(num.permonth * 12).round(1)
    d["pos"] = [len(d) - i for i in range(len(d))]
    return d


if __name__ == "__main__":
    b = barley()
    b["low"] = b.low.clip(lower=0)
    b["span"] = (b["mean"] + b.sd) - b.low
    write_table(b[["pos", "mean", "low", "span"]], __file__, "barley")
    write_table(interest()[["pos", "rate"]], __file__, "interest")
