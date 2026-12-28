"""Chart of chapter 43: income per head of Mexico, 1890-1929 (Maddison Project 2023), war years apart."""
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    d = maddison(["MEX"], since=1890)
    d = d[(d.year <= 1929) & d.gdppc.notna()][["year", "gdppc"]].round(0)
    war = (d.year >= 1911) & (d.year <= 1920)
    write_table(d[~war & (d.year <= 1910)].reset_index(drop=True), __file__, "gdp-before")
    write_table(d[war].reset_index(drop=True), __file__, "gdp-war")
    write_table(d[d.year >= 1921].reset_index(drop=True), __file__, "gdp-after")
