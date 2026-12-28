"""Chapter 21 of Book 6: output of three economies 1860-1913; prices of steel rails, refined oil and living, 1870-1900."""
import pandas as pd
from cited import load_cited
from econdata import maddison
from figout import write_table

COUNTRIES = {"USA": "usa", "GBR": "britain", "DEU": "germany"}


def output():
    """Real output, thousand million 2011 dollars: income per head times population."""
    d = maddison(list(COUNTRIES), 1865, 1913)
    d["gdp"] = d.gdppc * d["pop"] / 1e6
    return d.pivot(index="year", columns="iso3", values="gdp").rename(columns=COUNTRIES).round(1).reset_index()


def prices():
    d = load_cited(__file__, "prices").set_index("item")
    out = pd.DataFrame({"year": range(1870, 1901)})
    for item in ("rails", "oil", "living"):
        s = [float(d.loc[item, f"y{y}"]) for y in out.year]
        out[item] = [round(100 * v / s[0], 1) for v in s]
    return out


if __name__ == "__main__":
    write_table(output(), __file__, "output")
    write_table(prices(), __file__, "prices")
