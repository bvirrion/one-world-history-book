"""Christians in the Roman Empire, 100-300: the estimate quoted by Fousek and others (2018) and the steady growth between its two ends."""
import math

import pandas as pd
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "numbers")
    d["mid"] = (d.low + d.high) / 2
    d["below"], d["above"] = d.mid - d.low, d.high - d.mid
    a, b = d.mid
    rate = (b / a) ** (1 / 20)
    assert abs(rate - 1.342) < 0.002          # the 34.2 % a decade of the paper
    rows = [(100 + 10 * k, round(a * rate**k)) for k in range(21)]
    write_table(d[["year", "mid", "below", "above"]], __file__, "ends")
    write_table(pd.DataFrame(rows, columns=["year", "people"]), __file__, "growth")
    print("rate", rate, "doubling", 10 * math.log(2) / math.log(rate))
