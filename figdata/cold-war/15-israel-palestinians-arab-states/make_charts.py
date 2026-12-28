"""Estimates of the Palestinian refugees of 1948-49; GDP per person of four neighbours, 1950-1991 (Maddison)."""
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    c = load_cited(__file__, "refugees")
    c["low"], c["high"] = c.low / 1000, c.high / 1000  # thousands
    c["pos"] = range(len(c), 0, -1)
    write_table(c[["pos", "low", "high"]].assign(mid=(c.low + c.high) / 2, half=(c.high - c.low) / 2), __file__, "refugees")
    d = maddison(["ISR", "EGY", "JOR", "LBN"], since=1950, until=1991)
    write_table(d.pivot(index="year", columns="iso3", values="gdppc").reset_index(), __file__, "gdppc")
