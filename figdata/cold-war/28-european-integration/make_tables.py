"""Trade in goods as a share of output (JST), and the Community's farm prices against world prices, 1968/69."""
import pandas as pd
from econdata import jst
from figout import write_table

LINES = {"NLD": "netherlands", "DEU": "germany", "FRA": "france", "ITA": "italy", "GBR": "britain"}
# European Commission, The Agricultural Situation in the Community 1975, p. 171, as printed in ESRI Broadsheet 21, table 2.5.
PRICES = [("Butter", 504), ("Sugar", 355), ("Barley", 197), ("Wheat", 195), ("Maize", 178), ("Beef", 169), ("Eggs", 137), ("Pork", 134)]


def openness():
    d = jst()
    d = d[d.iso3.isin(LINES) & d.year.between(1950, 1990)].copy()
    d["open"] = 100 * (d.imports + d.exports) / 2 / d.gdp
    d = d.pivot(index="year", columns="iso3", values="open").rename(columns=LINES)
    return d[list(LINES.values())].reset_index()


def prices():
    return pd.DataFrame({"n": range(1, len(PRICES) + 1), "product": [p for p, _ in PRICES], "percent": [v for _, v in PRICES]})


if __name__ == "__main__":
    write_table(openness(), __file__, "openness")
    write_table(prices(), __file__, "prices")
