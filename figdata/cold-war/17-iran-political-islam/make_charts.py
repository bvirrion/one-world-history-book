"""GDP per person in Iran, Iraq and Turkey, 1950 to 1991 (Maddison 2023); Iranians living in towns and life expectancy (WDI)."""
from econdata import maddison, wdi
from figout import write_table

if __name__ == "__main__":
    m = maddison(["IRN", "IRQ", "TUR"], since=1950, until=1991).pivot(index="year", columns="iso3", values="gdppc")
    write_table(m.round(0).reset_index(), __file__, "gdp")
    u = wdi("SP.URB.TOTL.IN.ZS", ["IRN"], since=1960, until=1991)[["year", "value"]].rename(columns={"value": "urban"})
    s = wdi("SP.DYN.LE00.IN", ["IRN"], since=1960, until=1991)[["year", "value"]].rename(columns={"value": "life"})
    write_table(u.merge(s, on="year").round(1), __file__, "society")
