"""Charts of chapter 35: Soviet output as a share of the American (Maddison), and the dead of three wars and of the Khmer Rouge as published."""
from cited import load_cited
from econdata import maddison
from figout import write_table


def ratio():
    d = maddison(["USA", "SUN"], since=1950, until=1989)
    d["gdp"] = d.gdppc * d["pop"] / 1e9
    w = d.pivot(index="year", columns="iso3", values="gdp").reset_index()
    p = d.pivot(index="year", columns="iso3", values="gdppc").reset_index()
    w["ratio"] = 100 * w.SUN / w.USA
    w["person"] = 100 * p.SUN / p.USA
    return w


def wars():
    d = load_cited(__file__, "wars").drop(columns="ledger")
    d["low"], d["high"] = d["low"].astype(float), d["high"].astype(float)
    d["more"] = d.high - d.low
    d["pos"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(ratio(), __file__, "ratio")
    write_table(wars(), __file__, "wars")
