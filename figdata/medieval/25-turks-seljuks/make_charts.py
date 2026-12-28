"""Chart of chapter 25: Christian households per hundred in five Ottoman provinces of Anatolia, about 1520-1535 (Barkan, in Vryonis 1971)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "hearths").drop(columns="ledger")
    d["muslim"] = d["muslim"].astype(int)
    d["christian"] = d["christian"].astype(int)
    d["share"] = (100 * d["christian"] / (d["muslim"] + d["christian"])).round(1)
    d = d.sort_values("share", ascending=False)
    d["row"] = range(len(d))
    write_table(d[["row", "share"]], __file__, "hearths")
