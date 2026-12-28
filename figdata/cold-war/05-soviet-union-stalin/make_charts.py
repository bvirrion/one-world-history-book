"""Charts of chapter 5: men's life expectancy (World Bank), emigration of Soviet Jews (Tolts)."""
from cited import load_cited
from econdata import wdi
from figout import write_table

if __name__ == "__main__":
    w = wdi("SP.DYN.LE00.MA.IN", ["RUS", "USA", "FIN", "JPN"], since=1960, until=1990)
    write_table(w.pivot(index="year", columns="iso3", values="value").reset_index(), __file__, "men")
    write_table(load_cited(__file__, "emigration").drop(columns="ledger"), __file__, "emigration")
