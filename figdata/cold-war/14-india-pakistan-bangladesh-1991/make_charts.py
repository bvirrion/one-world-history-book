"""GDP per person 1950-1991 (Maddison) and life expectancy 1960-1991 (WDI) in South Asia."""
from econdata import maddison, wdi
from figout import write_table

if __name__ == "__main__":
    d = maddison(["IND", "PAK", "BGD", "IDN"], since=1950, until=1991)
    write_table(d.pivot(index="year", columns="iso3", values="gdppc").reset_index(), __file__, "gdppc")
    w = wdi("SP.DYN.LE00.IN", ["IND", "PAK", "BGD", "LKA"], since=1960, until=1991)
    write_table(w.pivot(index="year", columns="iso3", values="value").reset_index(), __file__, "life")
