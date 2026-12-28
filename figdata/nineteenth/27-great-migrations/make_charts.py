"""Charts of chapter 27: arrivals in four American countries (Ferenczi and Willcox 1929) and indentured Indians by colony."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "arrivals")
    for c in ("total", "us", "canada", "brazil", "argentina"):
        d[c] = d[c].astype(float)
    for c in ("us", "canada", "brazil", "argentina"):
        d[c] = (d["total"] * d[c] / 100 / 1000).round(1)
    write_table(d[["year", "us", "canada", "brazil", "argentina"]], __file__, "arrivals")

    e = load_cited(__file__, "indenture")
    e["thousands"] = (e["people"].astype(float) / 1000).round(1)
    e["rank"] = range(len(e), 0, -1)
    write_table(e[["rank", "thousands"]], __file__, "indenture")
