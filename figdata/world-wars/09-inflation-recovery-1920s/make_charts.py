"""Money, prices and the dollar in Germany by month; consumer prices in four countries; reparations and the current account."""
import pandas as pd
from cited import load_cited
from econdata import jst
from figout import write_table


def monthly():
    d = None
    for c in ("dollar", "wholesale", "money"):
        x = load_cited(__file__, f"monthly_{c}").drop(columns="ledger")
        d = x if d is None else d.merge(x, on="month")
    y = d.month.str[:4].astype(int)
    m = d.month.str[5:].astype(int)
    d.insert(0, "t", y + (m - 0.5) / 12)
    return d.drop(columns="month").astype(float)


def prices():
    """Consumer prices, 1913 = 100."""
    d = jst(["USA", "GBR", "FRA", "SWE"], 1913, 1929, ["cpi"]).pivot(index="year", columns="iso3", values="cpi")
    d = 100 * d / d.loc[1913]
    return d.reset_index()[["year", "USA", "GBR", "FRA", "SWE"]]


def reparations():
    d = load_cited(__file__, "reparations").drop(columns="ledger").astype(float)
    d["borrowed"] = -d.current_account
    return d[["year", "reparations", "borrowed"]]


if __name__ == "__main__":
    write_table(monthly(), __file__, "monthly", "%.10g")
    write_table(prices(), __file__, "prices")
    write_table(reparations(), __file__, "reparations")
