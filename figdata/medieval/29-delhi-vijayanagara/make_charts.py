"""Chart of chapter 29: price of one man of grain in jital in three reigns (Barani, al-Umari, Afif in Elliot and Dowson 3)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "grain")
    w = d.pivot(index="grain", columns="when", values="jital").loc[["wheat", "barley", "chickpeas"], ["Alauddin", "Muhammad", "Firuz"]].reset_index()
    write_table(w, __file__, "grain")
