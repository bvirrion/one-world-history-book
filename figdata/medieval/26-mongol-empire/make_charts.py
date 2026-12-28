"""Charts of chapter 26: registered households in the north and south of China, and notes printed each year (Yuan History, juan 58 and 93)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "households").drop(columns="ledger")
    for k in ("north", "south"):
        write_table(d.loc[d[k].notna() & (d[k].astype(str) != ""), ["year", k]], __file__, f"households_{k}")
    n = load_cited(__file__, "notes").drop(columns="ledger").astype(int)
    n["million"] = ((n["zhongtong"] + 5 * n["zhiyuan"] + 25 * n["zhida"]) / 1e6).round(3)
    write_table(n[["year", "million"]], __file__, "notes")
