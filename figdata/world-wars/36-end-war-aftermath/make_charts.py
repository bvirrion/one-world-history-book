"""Charts of chapter 36: the two families of estimates for Hiroshima and Nagasaki, and low and high counts of the war dead."""
from cited import load_cited
from figout import write_table


def span(name):
    d = load_cited(__file__, name).drop(columns="ledger")
    d["extra"] = (d["high"].astype(float) - d["low"].astype(float)).round(3)
    assert (d["extra"] >= 0).all()
    d["row"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    b = span("bombs")
    assert (b["high"] >= 1.7 * b["low"]).all()       # the high count is close to twice the low one
    write_table(b, __file__, "bombs")
    write_table(span("count"), __file__, "count")
