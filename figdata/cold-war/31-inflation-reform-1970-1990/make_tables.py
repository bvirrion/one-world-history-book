"""Consumer prices, unemployment and money, 1960-1990 (JST Macrohistory Database), and the averages quoted in the chapter."""
import numpy as np
import pandas as pd
from econdata import jst
from figout import write_table

FIVE = {"GBR": "britain", "USA": "usa", "DEU": "germany", "JPN": "japan", "FRA": "france"}
TABLE = ["JPN", "GBR", "ITA", "FRA", "USA", "DEU"]
SKIP = ["FRA", "BEL"]        # France: the money series changes definition in 1978; Belgium: no money series before 1979


def wide(v):
    return jst().pivot(index="year", columns="iso3", values=v).sort_index()


def inflation():
    return 100 * wide("cpi").pct_change()


def unemployment():
    return wide("unemp")


def money(a, b):
    """Growth in per cent a year between two years: broad money less real output, and consumer prices, by country."""
    d = jst()
    d = d.assign(output=d.rgdpmad * d["pop"])
    def rate(v):
        t = d.pivot(index="year", columns="iso3", values=v)
        return 100 * np.log(t.loc[b] / t.loc[a]) / (b - a)
    t = pd.DataFrame({"money": rate("money"), "excess": rate("money") - rate("output"), "prices": rate("cpi")})
    return t.drop(SKIP).dropna().round(2).reset_index()


def averages():
    p, u = inflation(), unemployment()
    rows = []
    for c in TABLE:
        s = p[c].loc[1965:1990]
        rows.append((c, *[p[c].loc[a:b].mean() for a, b in ((1961, 1970), (1971, 1980), (1981, 1990))], s.max(), s.idxmax(),
                     u[c][1973], u[c].loc[1980:1990].max(), u[c].loc[1980:1990].idxmax(), u[c][1990]))
    return pd.DataFrame(rows, columns="iso p60s p70s p80s peak peakyear u73 umax umaxyear u90".split()).round(1)


if __name__ == "__main__":
    for t, name in ((inflation(), "prices"), (unemployment(), "unemployment")):
        write_table(t.loc[1965:1990, list(FIVE)].rename(columns=FIVE).round(2).reset_index(), __file__, name)
    write_table(money(1970, 1980), __file__, "money70s")
    write_table(money(1980, 1990), __file__, "money80s")
    write_table(averages(), __file__, "averages")
