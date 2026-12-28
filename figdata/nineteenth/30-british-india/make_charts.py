"""Charts of chapter 30: British and Indian soldiers in India; the counted population of India, 1872-1911."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    a = load_cited(__file__, "army")
    a["row"] = range(1, len(a) + 1)
    write_table(a[["row", "british", "indian"]], __file__, "army")
    c = load_cited(__file__, "census")
    write_table(c[["year", "million"]], __file__, "census")
