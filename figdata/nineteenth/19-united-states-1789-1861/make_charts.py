"""Chapter 19 of Book 6: slaves and free black people at each census, 1790-1860."""
import pandas as pd
from cited import load_cited
from figout import write_table


def census():
    d = load_cited(__file__, "slaves")
    cols = [f"s{i}" for i in range(1, 9)]
    return pd.DataFrame({"year": range(1790, 1870, 10),
                         "slaves": [round(float(v) / 1e6, 3) for v in d.loc[0, cols]],
                         "free": [round(float(v) / 1e6, 3) for v in d.loc[1, cols]]})


if __name__ == "__main__":
    write_table(census(), __file__, "slaves")
