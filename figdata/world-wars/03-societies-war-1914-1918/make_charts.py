"""Government spending (Broadberry and Harrison 2005), consumer prices (JST R6), women at work in Britain (Andrews and Hobbs 1921)."""
from cited import load_cited
from econdata import jst
from figout import write_table

PRICES = {"DEU": "de", "FRA": "fr", "GBR": "uk", "ESP": "es", "USA": "us", "ITA": "it"}


def spending():
    """Per cent of GDP; one row a year, one column a country."""
    d = load_cited(__file__, "spending").drop(columns="ledger").set_index("country").astype(float).T
    d.columns = ["uk", "fr", "de", "us"]
    d.insert(0, "year", [int(c[1:]) for c in d.index])
    return d.reset_index(drop=True)


def prices():
    p = jst(list(PRICES), 1913, 1918, ["cpi"]).pivot(index="year", columns="iso3", values="cpi")
    p = (100 * p / p.loc[1913]).round(1)[list(PRICES)]
    p.columns = list(PRICES.values())
    return p.reset_index()


def revenue_share():
    """Central government revenue in per cent of spending, 1914-1918 together."""
    d = jst(["GBR", "FRA", "ITA"], 1914, 1918, ["revenue", "expenditure"]).groupby("iso3")[["revenue", "expenditure"]].sum()
    return (100 * d.revenue / d.expenditure).round(1)


def women():
    d = load_cited(__file__, "women").drop(columns=["ledger", "sector"]).astype(float)
    d.insert(0, "pos", range(len(d), 0, -1))
    return d[["pos", "change"]]


if __name__ == "__main__":
    write_table(spending(), __file__, "spending")
    write_table(prices(), __file__, "prices")
    write_table(women(), __file__, "women")
