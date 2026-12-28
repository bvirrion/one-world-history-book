"""Executions for religion in England by periods of five years; estimates of the loss of people of the Empire, 1618-1648."""
from cited import load_cited
from figout import write_table


def england():
    import pandas as pd
    out = pd.DataFrame({"year": range(1552, 1603, 5)})       # middle of 1550-54, 1555-59, ... 1600-04
    for col, name in (("mary", "mary"), ("elizabeth", "elizabeth")):
        d = load_cited(__file__, name)
        out[col] = [int(d[(d.year >= y - 2) & (d.year <= y + 2)].n.sum()) for y in out.year]
    return out


def loss():
    d = load_cited(__file__, "loss").drop(columns=["ledger"])
    d["mid"] = (d.low + d.high) / 2
    d["half"] = (d.high - d.low) / 2
    d["row"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(england(), __file__, "england")
    write_table(loss().drop(columns=["estimate"]), __file__, "loss")
    print(england().to_string())
