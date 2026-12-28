"""GDP per person by date of leaving gold; unemployment; American investment and federal spending."""
from econdata import jst, maddison
from figout import write_table

GOLD = ["GBR", "SWE", "JPN", "USA", "BEL", "FRA", "NLD", "DEU"]
JOBS = ["USA", "GBR", "DEU", "SWE", "NLD"]


def wide(d, value):
    return d.pivot(index="year", columns="iso3", values=value)


def gdp():
    d = wide(maddison(GOLD, 1929, 1939), "gdppc")
    return (100 * d / d.loc[1929]).reset_index()[["year"] + GOLD]


def jobs():
    return wide(jst(JOBS, 1929, 1939), "unemp").reset_index()[["year"] + JOBS]


def measures():
    d = jst(GOLD, 1929, 1939).copy()
    d["debt"], d["spend"], d["inv"] = 100 * d.debtgdp, 100 * d.expenditure / d.gdp, 100 * d.iy
    out = {v: wide(d, v) for v in ("debt", "spend", "inv", "unemp", "cpi")}
    out["cpi"] = 100 * out["cpi"] / out["cpi"].loc[1929]
    return out


if __name__ == "__main__":
    write_table(gdp(), __file__, "gdp")
    write_table(jobs(), __file__, "jobs")
