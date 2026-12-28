"""Chart of chapter 28: taxed land and tax in paddy of 22 villages given to the Thanjavur temple (Hultzsch 1891, nos. 4 and 5)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "villages").drop(columns="ledger")
    write_table(d[["veli", "kalam"]], __file__, "villages")
