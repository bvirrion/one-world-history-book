"""Charts of chapter 39: output per person of six countries, 1950 to 1991; rise of consumer prices in four countries."""
from econdata import jst, maddison
from figout import write_table

SIX = ["USA", "GBR", "JPN", "KOR", "ARG", "MEX"]
NAMES = {"USA": "usa", "GBR": "britain", "JPN": "japan", "DEU": "germany"}


def output():
    d = maddison(SIX, since=1950, until=1991)
    return d.pivot(index="year", columns="iso3", values="gdppc").reset_index()


def prices():
    d = jst(list(NAMES), since=1950, until=1991, cols=["cpi"])
    w = d.pivot(index="year", columns="iso3", values="cpi")
    return (100 * w.pct_change()).loc[1951:].rename(columns=NAMES).round(2).reset_index()


if __name__ == "__main__":
    write_table(output(), __file__, "output")
    write_table(prices(), __file__, "prices")
