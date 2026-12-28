"""Charts of chapter 20: registered persons 609-820 (Deng 2003) and jinshi graduates a year (Ma Duanlin's lists)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "registered").drop(columns="ledger")
    d["millions"] = (d.persons / 1e6).round(1)
    write_table(d[["year", "millions"]], __file__, "registered")
    write_table(d[d.year.isin([609, 705, 726, 755, 764, 820])][["year", "millions"]], __file__, "registered_labels")
    g = load_cited(__file__, "graduates").drop(columns="ledger")
    g["years"] = g["last"] - g["first"] + 1
    g["peryear"] = (g["total"] / g["years"]).round(1)
    g["mid"] = (g["first"] + g["last"] + 1) / 2
    g["row"] = range(len(g))
    write_table(g[["row", "first", "last", "total", "years", "peryear"]], __file__, "graduates")
