"""Chapter 15 of Book 6: wheat prices in shillings a quarter; population of Ireland."""
import pandas as pd
from cited import load_cited
from figout import write_table

SHILLINGS = 20 / 4.8665 * 8  # a dollar a bushel, in shillings a quarter of eight bushels

if __name__ == "__main__":
    u = load_cited(__file__, "usprice").drop(columns="ledger")
    u["p"] = (u.dollars * SHILLINGS).round(1)
    write_table(u[["year", "p"]], __file__, "us")
    k = load_cited(__file__, "ukprice").drop(columns="ledger")
    k["p"] = (k.s + k.d / 12).round(1)
    write_table(k[["year", "p"]], __file__, "uk")
    i = load_cited(__file__, "irishpop").drop(columns="ledger")
    i["million"], i["fall"] = pd.to_numeric(i.million), pd.to_numeric(i.fall)
    pop = []  # a census figure, or the one before less the printed decrease
    for r in i.itertuples():
        pop.append(r.million if pd.isna(r.fall) else pop[-1] * (1 - r.fall / 100))
    i["m"] = pd.Series(pop).round(2)
    write_table(i[["year", "m"]], __file__, "irishpop")
