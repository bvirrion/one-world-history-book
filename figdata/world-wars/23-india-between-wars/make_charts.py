"""GDP per person in four Asian countries; Congress share of the seats in eleven provinces, 1937."""
import pandas as pd
from cited import load_cited
from econdata import maddison
from figout import write_table


def gdp():
    d = maddison(["IND", "IDN", "LKA", "JPN"], 1913, 1945).pivot(index="year", columns="iso3", values="gdppc")
    d = (d / 1000).reset_index()[["year", "IND", "IDN", "LKA", "JPN"]]
    return d


def elections():
    d = load_cited(__file__, "elections")
    return pd.DataFrame({"y": range(len(d), 0, -1), "share": (100 * d.congress.astype(float) / d.seats.astype(float)).round(1)})


if __name__ == "__main__":
    write_table(gdp(), __file__, "gdp")
    write_table(gdp()[["year", "IDN"]].dropna(), __file__, "idn")
    write_table(elections(), __file__, "elections")
