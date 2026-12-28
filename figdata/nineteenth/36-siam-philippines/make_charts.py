"""Chart of chapter 36: Siam's rice exports, yearly means (Ingram's table, thousand piculs; here thousand tonnes at 60 kg a picul)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    c = load_cited(__file__, "rice")
    c["row"] = range(1, len(c) + 1)
    c["tonnes"] = (c["piculs"].astype(float) * 0.06).round(0)
    write_table(c[["row", "tonnes"]], __file__, "rice")
