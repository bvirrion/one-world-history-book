"""Charts of chapter 35: yearly crop payments to peasants in Java, by decade (de Zwart and others); income per person, Indonesia (Maddison)."""
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    c = load_cited(__file__, "crops")
    c["row"] = range(1, len(c) + 1)
    for k in ("coffee", "sugar", "other"):
        c[k] = c[k].astype(float) / 1000
    write_table(c[["row", "coffee", "sugar", "other"]], __file__, "crops")
    d = maddison(["IDN"], since=1815).dropna(subset=["gdppc"])
    write_table(d[d.year <= 1913][["year", "gdppc"]], __file__, "idn")
