"""Charts of chapter 4: GDP per person (Maddison), people leaving the GDR 1949-1961, men's life expectancy (World Bank)."""
from cited import load_cited
from econdata import maddison, wdi
from figout import write_table

if __name__ == "__main__":
    d = maddison(["CSK", "HUN", "POL", "AUT", "ITA", "ESP"], since=1950, until=1989)
    write_table(d.pivot(index="year", columns="iso3", values="gdppc").reset_index(), __file__, "gdppc")
    a = load_cited(__file__, "leavers").drop(columns="ledger")
    a["thousands"] = a.people / 1000
    write_table(a, __file__, "leavers")
    w = wdi("SP.DYN.LE00.MA.IN", ["CZE", "HUN", "POL", "AUT", "ITA"], since=1960, until=1989)
    write_table(w.pivot(index="year", columns="iso3", values="value").reset_index(), __file__, "men")
