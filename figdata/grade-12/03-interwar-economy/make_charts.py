"""Money and prices in Germany by month, 1920-1923; GDP per person of five countries, 1925-1939."""
from cited import load_cited
from econdata import maddison
from figout import write_table

LANDS = ["GBR", "USA", "FRA", "DEU", "SWE"]


def monthly():
    d = None
    for c in ("dollar", "wholesale", "money"):
        x = load_cited(__file__, f"monthly_{c}").drop(columns="ledger")
        d = x if d is None else d.merge(x, on="month")
    d.insert(0, "t", d.month.str[:4].astype(int) + (d.month.str[5:].astype(int) - 0.5) / 12)
    return d.drop(columns="month").astype(float)


def gdp():
    """GDP per person, 1929 = 100."""
    d = maddison(LANDS, 1925, 1939).pivot(index="year", columns="iso3", values="gdppc")
    return (100 * d / d.loc[1929]).round(1).reset_index()[["year"] + LANDS]


if __name__ == "__main__":
    write_table(monthly(), __file__, "monthly", "%.10g")
    write_table(gdp(), __file__, "gdp")
