"""GDP per person of six countries, 1960-1991 (Maddison 2023); manufacturing in GDP and life expectancy (WDI)."""
from econdata import maddison, wdi
from figout import write_table

ISOS = ["IDN", "MYS", "PHL", "MMR", "THA", "SGP"]


def wide(code, isos, since=1960, until=1991):
    d = wdi(code, isos, since=since, until=until)
    return d.pivot(index="year", columns="iso3", values="value").reset_index()


if __name__ == "__main__":
    d = maddison(ISOS, since=1960, until=1991)
    write_table(d.pivot(index="year", columns="iso3", values="gdppc").reset_index(), __file__, "gdppc")
    write_table(wide("NV.IND.MANF.ZS", ISOS), __file__, "manuf")
