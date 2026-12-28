"""Forms of rule in nineteen republics (Mainwaring, Brinks and Pérez-Liñán), and infant deaths in five countries."""
import pandas as pd
from cited import load_cited
from econdata import wdi
from figout import write_table

NAMES = {"D": "democratic", "S": "semidemocratic", "A": "authoritarian"}
INFANT = ["CUB", "CRI", "CHL", "MEX", "BRA"]


def spells():
    d = load_cited(__file__, "regimes").drop(columns="ledger")
    return d.assign(start=d.start.astype(int), end=d.end.astype(int))


def counts():
    s = spells()
    return pd.DataFrame([{"year": y, **{n: int(((s.start <= y) & (s.end >= y) & (s.rule == k)).sum()) for k, n in NAMES.items()}}
                         for y in range(1945, 1992)])


def infant():
    return wdi("SP.DYN.IMRT.IN", INFANT, 1960, 1991).pivot(index="year", columns="iso3", values="value").reset_index()


def rates():
    """Dead or disappeared in the lists of the commissions, per 100,000 inhabitants of one year."""
    pop = lambda iso, y: float(wdi("SP.POP.TOTL", [iso], y, y)["value"].iloc[0])
    rows = [("Guatemala", 23671 + 6159, "GTM", 1982), ("Argentina", 8961, "ARG", 1976), ("Chile", 3197, "CHL", 1973), ("Brazil", 434, "BRA", 1970)]
    return pd.DataFrame([{"country": n, "listed": k, "year": y, "population": pop(i, y), "rate": k / pop(i, y) * 1e5} for n, k, i, y in rows])


BARS = ["Argentina", "Brazil", "Uruguay", "Chile", "Bolivia", "Peru", "Venezuela", "Costa Rica", "Guatemala", "Nicaragua", "Mexico"]


def bars(rule):
    """Spells of one class: row of the country from the top, first year, length; a spell ends where the next begins."""
    s = spells()
    s = s[(s.rule == rule) & s.country.isin(BARS)]
    return pd.DataFrame({"row": [-BARS.index(c) for c in s.country], "start": s.start, "length": s.end + 1 - s.start})


if __name__ == "__main__":
    c = counts()
    write_table(c, __file__, "counts")
    write_table(infant().round(1), __file__, "infant")
    for k, n in NAMES.items():
        write_table(bars(k), __file__, "bars_" + n)
