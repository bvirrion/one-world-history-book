"""GDP per person in Malaya, the Philippines and Indonesia, 1913-1941; rubber output of the British Empire and of the others."""
import pandas as pd
from cited import load_cited
from econdata import maddison
from figout import write_table


def gdp():
    d = maddison(["MYS", "PHL", "IDN"], 1913, 1941).pivot(index="year", columns="iso3", values="gdppc")
    return (d / 1000).reset_index()[["year", "MYS", "PHL", "IDN"]]


def rubber():
    d = load_cited(__file__, "rubber")
    return pd.DataFrame({"x": [1, 2], "british": d.british.astype(float), "other": d.other.astype(float)})


if __name__ == "__main__":
    for c in ("MYS", "PHL", "IDN"):
        write_table(gdp()[["year", c]].dropna(), __file__, c.lower())
    write_table(rubber(), __file__, "rubber")
