"""Soviet census of 1937: believers by age; active Orthodox churches in Russia 1917-40."""
import pandas as pd
from cited import load_cited
from figout import write_table


def age():
    d = load_cited(__file__, "age")
    return pd.DataFrame({"x": range(1, len(d) + 1), "share": d.share.astype(float)})


def churches():
    d = load_cited(__file__, "churches")
    return pd.DataFrame({"x": range(1, len(d) + 1), "year": d.year.astype(int), "churches": d.churches.astype(float) / 1000})


if __name__ == "__main__":
    write_table(age(), __file__, "age")
    write_table(churches(), __file__, "churches")
