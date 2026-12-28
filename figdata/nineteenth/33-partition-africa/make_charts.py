"""Chart of chapter 33: Africa by ruling power in 1875 (land held) and in 1910, in million km2 (Encyclopaedia Britannica, 1911)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    a = load_cited(__file__, "area")
    a["row"] = range(len(a), 0, -1)
    for y in ("first", "last"):
        a[y] = (a[y] * 2.589988 / 1000).round(2)
    write_table(a[["row", "first", "last"]], __file__, "area")
