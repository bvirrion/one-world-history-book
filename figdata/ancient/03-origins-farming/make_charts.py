"""World population 10,000 to 1000 BC: the range of the published estimates (US Census Bureau's table)."""
import pandas as pd
from cited import load_cited
from figout import write_table


def worldpop():
    d = load_cited(__file__, "worldpop")
    for c in ("year", "low", "high"):
        d[c] = pd.to_numeric(d[c])
    d["bc"] = -d.year / 1000
    d["mid"] = (d.low + d.high) / 2
    d["half"] = (d.high - d.low) / 2
    return d[["bc", "low", "high", "mid", "half"]]


if __name__ == "__main__":
    write_table(worldpop(), __file__, "worldpop")
