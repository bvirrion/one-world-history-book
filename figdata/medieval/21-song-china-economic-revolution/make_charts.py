"""Charts of chapter 21: Song registers 1006-1110 (Deng 2003) and coins cast a year (dynastic histories; Deng and Zheng)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "registers").drop(columns="ledger")
    d["mhouse"] = (d.households / 1e6).round(1)
    d["mpers"] = (d.persons / 1e6).round(1)
    d["ratio"] = (d.persons / d.households).round(2)
    write_table(d[["year", "mhouse", "mpers", "ratio"]], __file__, "registers")
    c = load_cited(__file__, "coins").drop(columns="ledger")
    c["millions"] = (c.strings / 1000).round(2)
    c["row"] = range(len(c))
    write_table(c[["row", "year", "millions"]], __file__, "coins")
